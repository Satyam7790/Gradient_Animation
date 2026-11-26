# Mathematical verification

All scene values are based on `f(x,y)=x²+2y²` and `P=(1,1)`.

## Partial derivatives

Holding `y` fixed:

`[f(x+h,y)-f(x,y)]/h = [(x+h)²-x²]/h = 2x+h`, so the limit as `h→0` is `∂f/∂x=2x`.

Holding `x` fixed:

`[f(x,y+h)-f(x,y)]/h = 2[(y+h)²-y²]/h = 4y+2h`, so the limit as `h→0` is `∂f/∂y=4y`.

The gradient is therefore `∇f=(2x,4y)`. It is a vector in the two-dimensional input plane, not a generic tangent vector in three-dimensional space.

At `P=(1,1)`, the secant demonstrations use the same finite-difference expressions:

- In the x slice, `[f(1+h,1)-f(1,1)]/h = 2+h`, which tends to `2` as `h→0`.
- In the y slice, `[f(1,1+h)-f(1,1)]/h = 4+2h`, which tends to `4` as `h→0`.

The plotted tangent lines therefore have the exact slopes shown by the partial derivatives. The rise/run triangles use these local coordinate changes.

## Values at the selected point

- `f(1,1)=1+2=3`.
- `∇f(1,1)=(2,4)`.
- `|∇f(1,1)|=√(2²+4²)=√20=2√5`.
- Its unit direction is `(2,4)/(2√5)=(1/√5,2/√5)`.
- `∇f·u = 2/√5 + 8/√5 = 10/√5 = 2√5`.

For any unit vector `u`, Cauchy–Schwarz gives `∇f·u ≤ |∇f||u|=|∇f|`. Equality occurs when `u` points in the same direction as the gradient. Thus the largest directional derivative is `2√5`.

For a unit direction `u=(cos θ,sin θ)`, the animation's live rate display is
`Dᵤf(1,1)=(2,4)·(cos θ,sin θ)=2cos θ+4sin θ`.
It reaches its maximum when `(cos θ,sin θ)=(1/√5,2/√5)`, equivalently `θ=atan2(4,2)`, where the value is `2√5≈4.4721`.

## Contours and perpendicularity

Setting `f(x,y)=c` gives `x²+2y²=c`. For positive `c`, these are ellipses. At `P`, `c=3`.

If `r(t)` follows a level curve, then `f(r(t))=c` is constant, so the chain rule gives `0 = d(f(r(t)))/dt = ∇f·r'(t)`. The gradient is perpendicular to every tangent direction `r'(t)` at a regular point of the contour.

At `P`, `t=(2,−1)` is tangent because `(2,4)·(2,−1)=4−4=0`.

## 3D interpretation

The gradient `(2,4)` specifies a direction in the horizontal `(x,y)` input plane. The surface movement corresponding to a unit input direction `u` is the lifted path `(x(t),y(t),f(x(t),y(t)))`; its instantaneous height change is `∇f·u`. The amber arrow marks the input-plane vector. The cyan path marks a movement lifted onto the surface.
