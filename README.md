# Gran Turismo 7 · Type C telemetry

An experimental field map of the **368-byte Type C telemetry packet** from Gran Turismo 7. The map covers all 108 scalar entries at offsets `0x000–0x16F`, including fields whose meaning is still unknown. Offsets refer to a decrypted packet. The Type C extension starts at `0x158`. Earlier offsets are included so readers can interpret a complete capture.

**Registro 3.27 · 5 dicembre 2026.** Il corpus locale comprende 64 registrazioni, 492.411 pacchetti e 11 modelli identificati. E.T.uGuru ha organizzato le prove, guidato le vetture, variato gli assetti e registrato la telemetria. L’analisi numerica, il confronto fra ipotesi e la redazione sono stati svolti con assistenza IA. Questa è una mappa sperimentale indipendente.

| File | Contenuto |
| --- | --- |
| [campi.csv](campi.csv) | 108 campi in ordine di offset, con tipo di lettura, unità, evidenze e limiti. Gli estremi sono inclusivi e i numeri multibyte sono little-endian. |
| [flag.csv](flag.csv) | I 16 bit della parola uint16 a `0x08E–0x08F`. Le maschere si possono combinare. |
| [codici.csv](codici.csv) | Come interpretare marce, superfici, ruote, stati della trasmissione, comandi e valori speciali. |
| [categorie.csv](categorie.csv) | Le sette categorie ASCII, con esempi e conteggi locali. Il quarto byte è il terminatore NUL per le categorie documentate. |

**Certo** significa verificato nel dominio descritto sulla riga. **Incerto** indica che resta aperta una parte essenziale dell’interpretazione. **Non attribuito** indica che manca un’assegnazione funzionale. Per i campi i conteggi sono rispettivamente 96, 3 e 9. Il livello di certezza dell’unità è indicato separatamente. Le sigle E seguite da un numero identificano le prove del progetto. AS/AD/PS/PD corrispondono a FL/FR/RL/RR.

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
