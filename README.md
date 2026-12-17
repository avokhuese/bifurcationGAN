# BifurcationGAN — original notebook and pretrained weights

The first implementation of **BifurcationGAN** and **Oscillatory BifurcationGAN**: GANs for time-series augmentation whose generators follow Hopf-bifurcation dynamics, so they can represent both steady and oscillatory regimes and the switch between them.

This repository is the exploratory starting point. The maintained, benchmarked code lives in the repositories listed below.

## Contents

| File | Purpose |
|---|---|
| `Bifurcation_Again.ipynb` | Data loading, Standard GAN, BifurcationGAN, Hopf and oscillatory variants, LSTM-GAN, TTS-GAN, SigWGAN and SigCWGAN baselines; FID, error metrics, Wasserstein and gradient losses; inflection-point and instability analysis |
| `download_weights.py` | Fetches the pretrained generator/discriminator weights for every model in the notebook |

Datasets used: Jena climate temperature, plant-sensor humidity and USDT–USD prices.

## Quick start

```bash
git clone https://github.com/avokhuese/bifurcationGAN.git
cd bifurcationGAN
pip install torch numpy pandas scipy scikit-learn matplotlib jupyter
python download_weights.py      # ~26 MB of .pth files from the GitHub release
jupyter notebook Bifurcation_Again.ipynb
```

## The BifurcationGAN family

| Repository | What it contains |
|---|---|
| [Oscillatory-BifurcationGAN](https://github.com/avokhuese/Oscillatory-BifurcationGAN) | OB-GAN (coupled oscillators + Hopf dynamics), 6 baselines, ablation and training-dynamics studies |
| [Univariate-BifurcationGAN](https://github.com/avokhuese/Univariate-BifurcationGAN) | BifurcationGAN benchmark on 15 univariate aeon datasets, incl. a Diffusion-TS comparison |
| [Multivariate-BifurcationGAN](https://github.com/avokhuese/Multivariate-BifurcationGAN) | BifurcationGAN benchmark on 15 multivariate aeon datasets |
| [bifurcationGAN](https://github.com/avokhuese/bifurcationGAN) | Original exploratory notebook and pretrained weights |

## Citation

```bibtex
@article{victor2025bifurcationgan,
  title  = {BifurcationGAN: Dynamical Systems-Inspired Generative Models for Robust Time-Series Augmentation},
  author = {Victor, Alexander Okhuese and Ali, Muhammad Intizar},
  year   = {2025}
}
```

The oscillatory extension is published as OB-GAN in the *International Journal of Data Science and Analytics* (2026), [doi:10.1007/s41060-026-01141-6](https://doi.org/10.1007/s41060-026-01141-6).

## Commercial use

The code is released under the licence in this repository. For production use (hosted training, a maintained Python package, privacy/fidelity reporting, or a paid pilot on your own data), contact the author via the [GitHub profile](https://github.com/avokhuese).
