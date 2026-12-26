// Transposes known tensor fields through the packaged libraries. Exit 1 if any entry is wrong. Built and run by test.sh, on the box of slide_test.py or any case with a mesh.
#include "fvCFD.H"
// The function under test must come from the package, not be compiled afresh into this program: it is the form of T() that takes a temporary field and turns it over in place,
// from libcompressibleTurbulenceModels, as the friction term div(rho nuEff dev2(T(grad U))) calls it. The form that writes into another field (libfiniteVolume) is right even as shipped.
namespace Foam { extern template tmp<GeometricField<tensor, fvPatchField, volMesh>> T<fvPatchField, volMesh>(const tmp<GeometricField<tensor, fvPatchField, volMesh>>&); }
int main(int argc, char *argv[])
{
    #include "setRootCase.H"
    #include "createTime.H"
    #include "createMesh.H"
    const tensor A(1, 2, 3, 4, 5, 6, 7, 8, 9); int bad = 0; const char* N[9] = {"xx","xy","xz","yx","yy","yz","zx","zy","zz"};
    volTensorField F(IOobject("F", runTime.timeName(), mesh), mesh, dimensionedTensor("A", dimless, A));
    auto look = [&](const char* what, const tensor& got) { const tensor want = A.T(); for (direction d = 0; d < 9; d++) if (mag(got[d] - want[d]) > 1e-12) { Info << what << ": entry " << N[d] << " is " << got[d] << ", should be " << want[d] << endl; bad++; } };
    { tmp<volTensorField> t(new volTensorField("t", F)); const tmp<volTensorField> r(T(t)); look("transpose inside", r().primitiveField()[mesh.nCells()/2]); look("transpose on a patch", r().boundaryField()[0][0]); }
    // a rigid spin has no friction: grad U + its transpose, the heart of every friction term, must be nothing
    const tensor spin(0, 1, -2, -1, 0, 3, 2, -3, 0); tmp<volTensorField> w(new volTensorField("w", F)); w.ref().primitiveFieldRef() = spin; const tmp<volTensorField> wt(T(w)); const scalar s = gMax(mag(Field<tensor>(mesh.nCells(), spin) + wt().primitiveField())); Info << "rigid spin, grad U + its transpose: " << s << " (should be 0)" << endl; if (s > 1e-12) bad++;
    Info << (bad ? "WRONG" : "right") << nl; return bad ? 1 : 0;
}
