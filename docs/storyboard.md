# The Gradient — visual storyboard

**Format:** 16:9 landscape · 1920 × 1080 · 30 fps  
**Runtime target:** about 5:00 · six connected scenes  
**Visual system:** #10131C background, blue surface, cyan coordinate cuts, amber gradient #E5A45B, restrained wire lines, large formula hierarchy.

| Time | Scene | Visual and teaching beat |
|---|---|---|
| 0:00–0:35 | 1. The hook | Begin in darkness with an x-y grid. Bend the grid into a blue landscape, trace a moving point, and fan out four equal-step routes. Show their height changes, then ask which direction climbs fastest and reveal the title. |
| 0:35–1:15 | 2. Function as a world | Start from a flat input grid and lift the same mesh into `z=f(x,y)=x²+2y²`. Map three colored input points to their heights with vertical guides. Move a sample across the bowl, orbit, and close on `P=(1,1)`. |
| 1:15–2:05 | 3. Partial derivatives | Cut the surface at `y=1`. Sweep a point along `f(x,1)=x²+2`; draw a secant and shrink its run into a tangent with a rise/run triangle. Rotate the cut to `x=1`, repeat for `f(1,y)=1+2y²`, and compare both slice graphs side by side: slopes 2 and 4. |
| 2:05–3:15 | 4. The gradient | Look straight down at the input plane. Add `(2,0)` and `(0,4)` head to tail into a large amber `(2,4)`. Rotate a unit direction around `P` while a signed rate meter displays `2cosθ+4sinθ`; align it with the gradient and mark `2√5` and `(1/√5,2/√5)`. Return to the bowl: the amber vector stays in the input plane while a cyan route and moving point show its lift. |
| 3:15–4:15 | 5. Contours | Turn the bowl into a top-down map of ellipses `x²+2y²=c`. Label levels and highlight `c=3`. Move a point around the level while gradient and tangent arrows rotate with a right-angle marker. Then step outward in the gradient direction and show the height readout increase. |
| 4:15–5:00 | 6. Visual conclusion | Keep a large 3D surface at left and a contour inset at right. Show both partial directions, the gradient in the input plane, and a point moving synchronously across the bowl and contour map. Bring in three concise takeaways while the geometry remains visible. |

## Composition and motion

- Change viewpoint by teaching beat: oblique landscape, mapping orbit, side-on slice cuts, top-down vector plane, top-down contours, then a split surface/map finale.
- Use roughly two-thirds of the frame for the active mathematical object. Keep labels beside the geometry they describe and use short captions.
- The partial derivative scenes use a secant limit and a visible rise/run triangle; equations support the movement instead of replacing it.
- The direction meter updates continuously. At `θ=atan2(4,2)`, the rate reaches `2√5`; the unit direction is `(1/√5,2/√5)`.
- The amber gradient arrow is always in the two-dimensional input plane. Cyan marks a path lifted onto the 3D surface.
- Final video is silent by design. `narration.md` includes timing cues for a later human-recorded voice-over.
