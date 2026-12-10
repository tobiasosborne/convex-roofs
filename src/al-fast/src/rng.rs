//! Fast deterministic PRNG (Xoshiro256++) for reproducible multi-threaded sampling.

use num_complex::Complex64;

#[derive(Clone, Debug)]
pub struct Rng {
    s: [u64; 4],
}

impl Rng {
    pub fn from_seed(mut seed: u64) -> Self {
        let mut s = [0u64; 4];
        for x in &mut s {
            seed = seed.wrapping_add(0x9e3779b97f4a7c15);
            let mut z = seed;
            z = (z ^ (z >> 30)).wrapping_mul(0xbf58476d1ce4e5b9);
            z = (z ^ (z >> 27)).wrapping_mul(0x94d049bb133111eb);
            *x = z ^ (z >> 31);
        }
        Self { s }
    }

    pub fn split(&mut self, idx: u64) -> Self {
        let base = self.next_u64();
        Self::from_seed(base ^ idx.wrapping_mul(0x9e3779b97f4a7c15))
    }

    #[inline]
    pub fn next_u64(&mut self) -> u64 {
        let result = (self.s[0].wrapping_add(self.s[3]))
            .rotate_left(23)
            .wrapping_add(self.s[0]);
        let t = self.s[1] << 17;
        self.s[2] ^= self.s[0];
        self.s[3] ^= self.s[1];
        self.s[1] ^= self.s[2];
        self.s[0] ^= self.s[3];
        self.s[2] ^= t;
        self.s[3] = self.s[3].rotate_left(45);
        result
    }

    /// Uniform float in (0, 1).
    #[inline]
    pub fn uniform01(&mut self) -> f64 {
        // 53 bits of precision, strictly in (0, 1)
        ((self.next_u64() >> 11) as f64 + 0.5) * (1.0 / ((1u64 << 53) as f64))
    }

    /// Standard complex normal CN(0, 1) = (N(0,1) + i N(0,1)) / sqrt(2).
    #[inline]
    pub fn complex_normal(&mut self) -> Complex64 {
        let u1 = self.uniform01();
        let u2 = self.uniform01();
        let r = (-u1.ln()).sqrt();
        let theta = std::f64::consts::TAU * u2;
        let (s, c) = theta.sin_cos();
        Complex64::new(r * c, r * s)
    }
}
