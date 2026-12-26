// Mesh motion and gas path for the steam engine.
// engineMotion: named cell zones follow a table of time; no equation is solved, so nothing can drift. constant/dynamicMeshDict:
//   dynamicFvMesh dynamicMotionSolverFvMesh; motionSolverLibs (...); motionSolver engineMotion;
//   engineMotionCoeffs { axis (1 0 0); zones { valveR { share ((x0 0)(x1 1)(x2 1)(x3 0)); table table ((t dx) ...); } } }
//   Every point of the zone moves by dx times share, share read off the list at the place along the axis the point has in the mesh as made (m). All 1: rigid. 0 to 1: stretched between cover and piston.
// tubeBank: velocity at the front ends of the tubes. The gas in tubes and firebox is carried as in analysis/breath.mjs, one mass and one volume, and answers the pressure the solution has at the patch:
//   In dm/dt = pf - p - kT m|m|;  Cf dpf/dt = air + coal - m;  air from kA a^2 + kB a^1.8 = -pf.   pf, the draught on the fire, is printed every step ("tubeBank").
#include "points0MotionSolver.H"
#include "addToRunTimeSelectionTable.H"
#include "Function1.H"
#include "cellZoneMesh.H"
#include "polyMesh.H"
#include "syncTools.H"
#include "Tuple2.H"
#include "fixedValueFvPatchFields.H"
#include "volFields.H"
#include "surfaceFields.H"
#include "fvPatchFieldMapper.H"
namespace Foam
{
class engineMotion : public points0MotionSolver
{
    vector axis_; List<labelList> pts_; List<scalarList> w_; PtrList<Function1<scalar>> tab_;
public:
    TypeName("engineMotion");
    engineMotion(const polyMesh& mesh, const IOdictionary& dict)
    : points0MotionSolver(mesh, dict, typeName), axis_(coeffDict().getOrDefault<vector>("axis", vector(1,0,0)))
    {
        const dictionary& Z = coeffDict().subDict("zones"); const wordList names(Z.toc()); const label n = names.size();
        pts_.setSize(n); w_.setSize(n); tab_.setSize(n); boolList taken(mesh.nPoints(), false);
        forAll(names, i)
        {
            const dictionary& d = Z.subDict(names[i]); const label id = mesh.cellZones().findZoneID(names[i]);
            if (id < 0) FatalErrorInFunction << "no cell zone " << names[i] << exit(FatalError);
            boolList in(mesh.nPoints(), false); for (const label c : mesh.cellZones()[id]) for (const label f : mesh.cells()[c]) for (const label p : mesh.faces()[f]) in[p] = true;
            syncTools::syncPointList(mesh, in, orEqOp<bool>(), false);
            const List<Tuple2<scalar, scalar>> S(d.lookup("share")); DynamicList<label> L; DynamicList<scalar> W;
            forAll(in, p) if (in[p])
            {
                if (taken[p]) FatalErrorInFunction << "a point of " << names[i] << " belongs to two moving zones" << exit(FatalError);
                const scalar x = points0()[p] & axis_; scalar w = x <= S[0].first() ? S[0].second() : S[S.size() - 1].second();
                for (label k = 1; k < S.size(); k++) if (x > S[k-1].first() && x <= S[k].first()) w = S[k-1].second() + (S[k].second() - S[k-1].second())*(x - S[k-1].first())/(S[k].first() - S[k-1].first());
                taken[p] = true; L.append(p); W.append(w);
            }
            pts_[i].transfer(L); w_[i].transfer(W); tab_.set(i, Function1<scalar>::New("table", d, &mesh));
            Info << "engineMotion: " << names[i] << ' ' << returnReduce(pts_[i].size(), sumOp<label>()) << " points" << endl;
        }
    }
    virtual tmp<pointField> curPoints() const
    {
        tmp<pointField> tp(new pointField(points0())); pointField& p = tp.ref(); const scalar t = mesh().time().value();
        forAll(pts_, i) { const scalar d = tab_[i].value(t); forAll(pts_[i], k) p[pts_[i][k]] += axis_*d*w_[i][k]; }
        return tp;
    }
    virtual void solve() {}
};
defineTypeNameAndDebug(engineMotion, 0);
addToRunTimeSelectionTable(motionSolver, engineMotion, dictionary);

class tubeBankFvPatchVectorField : public fixedValueFvPatchVectorField
{
    scalar In_, kT_, kA_, kB_, coal_, Cf_, pOut_, whole_, m_, pf_, a_, m0_, pf0_; label step_;
public:
    TypeName("tubeBank");
    tubeBankFvPatchVectorField(const fvPatch& p, const DimensionedField<vector, volMesh>& iF) : fixedValueFvPatchVectorField(p, iF), In_(1), kT_(0), kA_(0), kB_(0), coal_(0), Cf_(1), pOut_(101325), whole_(1), m_(0), pf_(0), a_(1), m0_(0), pf0_(0), step_(-1) {}
    tubeBankFvPatchVectorField(const fvPatch& p, const DimensionedField<vector, volMesh>& iF, const dictionary& d) : fixedValueFvPatchVectorField(p, iF, d), In_(d.get<scalar>("inertance")), kT_(d.get<scalar>("kTubes")), kA_(d.get<scalar>("kAsh")), kB_(d.get<scalar>("kBed")), coal_(d.get<scalar>("coal")), Cf_(d.get<scalar>("Cf")), pOut_(d.getOrDefault<scalar>("pOutside", 101325)), whole_(d.getOrDefault<scalar>("whole", 1)), m_(d.get<scalar>("m")), pf_(d.get<scalar>("pf")), a_(m_ - coal_), m0_(m_), pf0_(pf_), step_(-1) {}
    tubeBankFvPatchVectorField(const tubeBankFvPatchVectorField& o, const fvPatch& p, const DimensionedField<vector, volMesh>& iF, const fvPatchFieldMapper& m) : fixedValueFvPatchVectorField(o, p, iF, m), In_(o.In_), kT_(o.kT_), kA_(o.kA_), kB_(o.kB_), coal_(o.coal_), Cf_(o.Cf_), pOut_(o.pOut_), whole_(o.whole_), m_(o.m_), pf_(o.pf_), a_(o.a_), m0_(o.m0_), pf0_(o.pf0_), step_(o.step_) {}
    tubeBankFvPatchVectorField(const tubeBankFvPatchVectorField& o, const DimensionedField<vector, volMesh>& iF) : fixedValueFvPatchVectorField(o, iF), In_(o.In_), kT_(o.kT_), kA_(o.kA_), kB_(o.kB_), coal_(o.coal_), Cf_(o.Cf_), pOut_(o.pOut_), whole_(o.whole_), m_(o.m_), pf_(o.pf_), a_(o.a_), m0_(o.m0_), pf0_(o.pf0_), step_(o.step_) {}
    virtual tmp<fvPatchVectorField> clone() const { return tmp<fvPatchVectorField>(new tubeBankFvPatchVectorField(*this)); }
    virtual tmp<fvPatchVectorField> clone(const DimensionedField<vector, volMesh>& iF) const { return tmp<fvPatchVectorField>(new tubeBankFvPatchVectorField(*this, iF)); }
    virtual void updateCoeffs()
    {
        if (updated()) return;
        const fvPatchField<scalar>& p = patch().lookupPatchField<volScalarField, scalar>("p"); const fvPatchField<scalar>& r = patch().lookupPatchField<volScalarField, scalar>("rho"); const scalar A = gSum(patch().magSf()), dt = db().time().deltaTValue(), ps = gSum(p*patch().magSf())/A - pOut_;
        if (db().time().timeIndex() != step_) { if (step_ >= 0) Info << "tubeBank " << db().time().value() << ' ' << m_ << ' ' << pf_ << ' ' << ps << endl; step_ = db().time().timeIndex(); m0_ = m_; pf0_ = pf_; }
        scalar x = max(1e-4, mag(a_)); const scalar D = mag(pf0_); for (label i = 0; i < 40; i++) { const scalar f = kA_*x*x + kB_*pow(x, 1.8) - D, g = 2*kA_*x + 1.8*kB_*pow(x, .8), y = max(.2*x, x - f/g); if (mag(y - x) < 1e-8*x) { x = y; break; } x = y; }
        a_ = pf0_ < 0 ? x : -x; pf_ = pf0_ + dt/Cf_*(a_ + coal_ - m0_); m_ = (m0_ + dt/In_*(pf_ - ps))/(1 + dt/In_*kT_*mag(m0_));          // resistance implicit, so that a long step is safe
        const scalar R = gSum(r*patch().magSf()); operator==(-patch().nf()*(m_*whole_/max(R, SMALL))); fixedValueFvPatchVectorField::updateCoeffs();
    }
    virtual void write(Ostream& os) const
    {
        fvPatchVectorField::write(os); os.writeEntry("inertance", In_); os.writeEntry("kTubes", kT_); os.writeEntry("kAsh", kA_); os.writeEntry("kBed", kB_); os.writeEntry("coal", coal_); os.writeEntry("Cf", Cf_); os.writeEntry("pOutside", pOut_); os.writeEntry("whole", whole_); os.writeEntry("m", m_); os.writeEntry("pf", pf_); writeEntry("value", os);
    }
};
makePatchTypeField(fvPatchVectorField, tubeBankFvPatchVectorField);
}
