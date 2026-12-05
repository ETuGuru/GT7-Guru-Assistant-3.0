# Gran Turismo 7 · Type C telemetry

An experimental field map of the **368-byte Type C telemetry packet** from Gran Turismo 7. The map covers all 108 scalar entries at offsets `0x000–0x16F`, including fields whose meaning is still unknown. Offsets refer to a decrypted packet. The Type C extension starts at `0x158`. Earlier offsets are included so readers can interpret a complete capture.

**Field register 3.27, 5 December 2026.** The local dataset contains 492,411 packets from 64 recordings and 11 identified car models. E.T.uGuru designed the tests, drove the cars, changed the setups and recorded the telemetry. AI assisted with the numerical analysis, comparison of hypotheses and writing.

[Download Excel workbook](https://github.com/ETuGuru/GT7-Guru-Assistant-3.0/raw/refs/heads/main/GT7-Type-C-Telemetry.xlsx)

| File | Contents |
| --- | --- |
| [fields.csv](fields.csv) | The 108 fields in packet order, with data types, units, evidence and limits. Byte ranges are inclusive. Multibyte numbers use little-endian order. |
| [flags.csv](flags.csv) | The 16 bits of the unsigned flag word at `0x08E-0x08F`. Multiple flags can be set at once. |
| [codes.csv](codes.csv) | A guide to gear codes, surfaces, wheels, transmission states, controls and special values. |
| [categories.csv](categories.csv) | Seven ASCII vehicle category codes, with examples and local packet counts. The fourth byte is the NUL terminator for the documented codes. |

**Verified** (96 fields) means the evidence supports the stated meaning under the conditions described in that row. **Uncertain** (3) means an essential part of the interpretation remains open. **Unassigned** (9) means the function is unknown. The field map reports confidence in the unit separately. References such as E39 identify project experiments. Wheel labels are relative to the driver: FL = front left, FR = front right, RL = rear left and RR = rear right.

## Three findings to reproduce

### 0x168 · Left-front steering angle and wheelbase reference

Let θ be the left-front wheel angle in radians at `0x160`. For the cars and setups tested, the signal at `0x168` follows **L(θ) = A + B sin(θ) + C cos(θ)**. The coefficients are fitted per configuration. L(0) agrees with the nominal wheelbase where a model-specific reference was available. Front toe can leave a nonzero wheel angle with the steering wheel centred. The two geometric points used internally by the game remain unidentified.

The [CSV excerpt](rsr-0x168.csv) contains two measured channels from two Porsche 911 RSR (991) ’17 captures, CarID 3311. Within each recording we selected records with that ID and flag bit 0 set, retaining every sixteenth qualifying record in acquisition order. The record index starts at one. Bit 0 here is a sample selection condition. The calibration run spans about 0.546 rad of steering angle. The second run covers a narrower interval of about 0.00846 rad.

With Python 3 and NumPy installed, run `python check_0x168.py` from this repository. The [script](check_0x168.py) fits 2,434 samples on the first run and applies the same coefficients to 113 samples on the second. Expected validation RMSE is approximately **7.70 × 10⁻⁸ m**. This residual measures agreement between two digital telemetry channels. It does not measure the physical accuracy of wheelbase to that precision.

### 0x140–0x14F · Wheel assignment on the Škoda Vision Gran Turismo

The four signed floats at `0x140`, `0x144`, `0x148` and `0x14C` correspond to **FL, FR, RL and RR** on the tested Škoda. E41 compared all 24 wheel permutations and seven time alignments in 43 coast episodes across eight qualifying sessions (1,710 samples). In first gear above 70 km/h, after at least 30 samples with both pedals released, the left/right magnitude ratios agreed best with the angular speeds of the corresponding wheels one packet earlier. A public Corvette CX.R recording supported the front pair independently. Physical quantity and units remain open. [Corvette replay used for comparison](https://github.com/zetetos/gt-telemetry/blob/96007fc0a1f25ab4bcefe7007e4dca81166667a1/data/replays/demo.gtz)

### 0x08C · Eighth gear A/B/A on the Giulia GTAm

For the Giulia GTAm ’20, CarID 3411, T3 setup and metric HUD, changing eighth gear from **1.018 → 1.100 → 1.018** produced stable readings of **301 → 281 → 301**. The driver kept the final drive setting fixed. The first seven transmitted ratios were identical. We read 281 throughout 715 stationary packets in B, and 301 at rest after the return to A. The simple inverse-ratio prediction from the first point rounds to 279 at B. The game's general speed formula remains open.

## Community references

The public discussions below predate these experiments and describe the packet extensions, the left-wheelbase interpretation and observations on the four-component signal. Our contribution is the controlled comparison and its stated scope. The local capture series contains five of the seven documented vehicle categories and four of the six documented surface letters.

- [Discussion of the Type C extension, steering, surfaces and categories](https://github.com/Nenkai/PDTools/issues/18)
- [Earlier discussion of propulsion signals](https://github.com/Nenkai/PDTools/issues/14)
