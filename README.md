# encoder-velocity

A minimal conversion from signed encoder-count change to wheel angular velocity.

## How it works

It computes ω = 2π Δcounts/(counts_per_rev · Δt). The output is radians per second; the sign follows the sign of the count difference.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m encoder_velocity '{"delta_counts":20,"counts_per_rev":400,"dt_s":0.1}'
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

This assumes the encoder count and counts-per-revolution convention are already correct. It does not handle missed edges, quadrature decoding, debounce, filtering, wheel slip, or sensor calibration.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
