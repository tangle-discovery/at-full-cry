// The mend, to be preloaded: LD_PRELOAD=transposeMend.so solver ...  Built by test.sh.
// The package's T(tmp<tensor field>) turns the field over in place, through a loop whose pointers are declared __restrict__ (never overlapping) although both point at the same array.
// The compiler may then write entry xz before it has read it for zx. Here each tensor is copied out first.
#include "tensorField.H"
namespace Foam
{
template<> void T<tensor>(Field<tensor>& r, const UList<tensor>& f) { for (label i = 0; i < f.size(); i++) { const tensor a(f[i]); r[i] = tensor(a.xx(), a.yx(), a.zx(), a.xy(), a.yy(), a.zy(), a.xz(), a.yz(), a.zz()); } }
}
#include "fvCFD.H"
namespace Foam
{
template tmp<GeometricField<tensor, fvPatchField, volMesh>> T<fvPatchField, volMesh>(const tmp<GeometricField<tensor, fvPatchField, volMesh>>&);
template void T<fvPatchField, volMesh>(GeometricField<tensor, fvPatchField, volMesh>&, const GeometricField<tensor, fvPatchField, volMesh>&);
}
