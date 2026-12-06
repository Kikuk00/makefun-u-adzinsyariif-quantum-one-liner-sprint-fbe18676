# Strategy

## The joke

> I tried to ghost my quantum computer, but we're entangled — every time I ignore it, it instantly knows, and honestly, that's the healthiest relationship I've ever had.

## Construction

- **Setup:** "I tried to ghost my quantum computer" — a modern, relatable
  social move (ghosting) applied to a machine.
- **Turn:** entanglement is literal physics — measuring or acting on one
  entangled qubit instantly affects its partner, no matter the distance.
  Ghosting is therefore physically impossible.
- **Twist / payoff:** "...that's the healthiest relationship I've ever had"
  — inverts the complaint into praise. The thing that makes ghosting fail
  (instant, unavoidable knowledge) is reframed as the one thing every
  relationship is supposed to have: no secrets, instant honesty.
- **Voice:** first-person, spoken about a quantum computer, curious about
  its strangeness rather than lecturing.
- **Avoided clichés:** no dead-and-alive Schrödinger's cat, no "two places
  at once" superposition gag, no "42", no pun bolted onto jargon. The
  physics (entanglement = instant correlated state) does the comic work
  itself, and nothing in the line explains it.

## Judge fit

- On-topic (entanglement / quantum computer) — criterion 1.
- Real turn of wit, not a pun — criterion 2.
- Ghosting + entanglement is not the first obvious gag — criterion 3.
- First-person quantum-computer voice — criterion 4.
- Single clean line, 167 chars, nothing the joke doesn't need — criterion 5.

## Implementation

`main.py` is a single constant plus gate asserts (1–280 chars, no newline)
and a tiny output-dir resolver. Deterministic: same bytes every run.
Standard library only, no network, no secrets.
