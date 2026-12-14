import numpy as np

from responsum.response import InstrumentResponse, OGIPResponse, RSP2


def _response(rng, n_out=8, n_in=12):
    matrix = rng.uniform(0.0, 50.0, (n_out, n_in))
    ebounds = np.geomspace(8.0, 1000.0, n_out + 1)
    mc = np.geomspace(5.0, 2000.0, n_in + 1)
    return matrix, ebounds, mc


def test_to_fits_roundtrip(tmp_path):
    matrix, ebounds, mc = _response(np.random.default_rng(1))
    InstrumentResponse(matrix, ebounds, mc).to_fits(
        str(tmp_path / "r.rsp"), "GLAST", "GBM", overwrite=True)

    back = OGIPResponse(str(tmp_path / "r.rsp"))
    # the OGIP writer stores float32
    assert np.allclose(back.matrix, matrix.astype(np.float32), rtol=1e-6)
    assert np.allclose(back.ebounds, ebounds.astype(np.float32), rtol=1e-6)
    assert np.allclose(back.monte_carlo_energies, mc.astype(np.float32),
                       rtol=1e-6)


def test_rsp2_roundtrip(tmp_path):
    rng = np.random.default_rng(2)
    m1, ebounds, mc = _response(rng)
    m2 = rng.uniform(0.0, 50.0, m1.shape)
    path = tmp_path / "r.rsp2"
    RSP2(mc, ebounds, [m1, m2], "GLAST", "GBM",
         tstart=[0.0, 10.0], tstop=[10.0, 20.0]).writeto(str(path))

    for k, m in ((1, m1), (2, m2)):
        back = OGIPResponse(f"{path}{{{k}}}")
        assert np.allclose(back.matrix, m.astype(np.float32), rtol=1e-6)
