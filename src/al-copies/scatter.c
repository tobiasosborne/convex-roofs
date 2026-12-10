/* Collect coefficients of ||sum C_ab z^a conjugate(z)^b||_F^2.
   No BLAS here. The multiplicity of one output sum is <= binom(k,floor(k/2))^2. */
#include <stdint.h>
#include <stddef.h>
void collect(int n, int m, int offset, int rows, int nb, const int32_t *ab,
             const int32_t *ix, const double *weights, const double *gram,
             const double *ce, const double *cn, double dot, double sum,
             double *matrix, double *error) {
    for (int u=0; u<rows; ++u) {
        int i=offset+u;
        for (int j=0; j<m; ++j) {
            int l=ix[ab[2*i]*nb+ab[2*j+1]], r=ix[ab[2*j]*nb+ab[2*i+1]];
            size_t k=(size_t)l*n+r, t=(size_t)u*m+j;
            double den=weights[l]*weights[r], re=gram[2*t]/den, im=gram[2*t+1]/den;
            matrix[2*k]+=re; matrix[2*k+1]+=im;
            error[k]+=(cn[i]*ce[j]+ce[i]*cn[j]+ce[i]*ce[j]+dot*cn[i]*cn[j]+1e-140)/den
                       +sum*(__builtin_fabs(re)+__builtin_fabs(im));
        }
    }
}

