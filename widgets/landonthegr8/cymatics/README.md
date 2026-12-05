# cymatics

Sand on a vibrating plate is pushed off the parts that move and piles up where the plate
stands still, drawing that mode's nodal lines: a Chladni figure. This tile is that, in 3D.

- The plate is a square one clamped nowhere, so its modes are
  `s(u,v) = cos(m·πu)·cos(n·πv) − cos(n·πu)·cos(m·πv)`, and its flexural frequencies go as
  `f = K(m² + n²)`. `K = (π/2)√(D/ρh)/L²` is about 41.6 Hz for a 1 mm steel plate 24 cm square,
  which puts the 28 figures of `m < n` between 208 Hz and 4701 Hz. The header shows which
  figure is on the plate and the frequency a real plate of that size would answer with.
- The 800 grains are not drawn onto the lines: each one reads the slope of the field under it
  and walks downhill in |amplitude| until the slope runs out, which happens on a nodal line.
  The jitter is largest where the plate moves most, so a grain that lands on a live part is
  shaken off again. The step is deliberately small — a figure takes most of its ten seconds to
  gather, and nothing on the tile ever stands still.
- The plate climbs its ladder of modes a step every ten seconds. A new track starts it somewhere
  of its own, picked from the title, so the same song always opens on the same figure, and the
  media volume drives how hard the plate is struck. It reads no audio and runs no commands: the
  figures are the plate's own, not an analysis of what is playing.
- A tap steps to the next figure and holds the plate there for ten seconds. The hairline along
  the bottom is how far the figure showing has got.

Battery saver drops it to 10 frames a second. On an older phone, lower `COUNT`.
