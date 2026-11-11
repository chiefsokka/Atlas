/**
 * Palette definitions for the Atlas equation editor (the ribbon above the equation box).
 * Every button has an icon (LaTeX shown in the ribbon) and an insert string (LaTeX inserted into the equation).
 * `#?` = an empty slot the student fills in, `#@` = whatever is currently selected.
 */
export interface PBtn {
  tip: string;
  /** LaTeX for the ribbon icon (defaults to ins) */
  i?: string;
  /** LaTeX inserted into the equation */
  ins: string;
  /** text command for plain-text insertion instead of LaTeX */
  text?: boolean;
}
export type PGroup = PBtn[][]; // rows of buttons
export interface PTab {
  id: string;
  /** LaTeX shown on the tab */
  label: string;
  tip: string;
  groups: PGroup[];
  accent?: boolean;
}

/** green empty slot used in icons */
export const SLOT = "\\textcolor{#3f8f55}{\\scriptstyle\\square}";
const S = SLOT;
const b = (tip: string, ins: string, i?: string): PBtn => ({ tip, ins, i });
/** symbol button: icon and insert are the same */
const y = (tip: string, ins: string): PBtn => ({ tip, ins });

export const TABS: PTab[] = [
  {
    id: "algebra",
    label: "\\sqrt{\\square}\\ \\tfrac{\\square}{\\square}",
    tip: "Fractions, roots and common symbols",
    groups: [
      [
        [b("Fraction", "\\frac{#@}{#?}", `\\tfrac{${S}}{${S}}`), b("Square root", "\\sqrt{#@}", `\\sqrt{${S}}`)],
        [b("Slash fraction", "{#@}/{#?}", `${S}/${S}`), b("nth root", "\\sqrt[#?]{#@}", `\\sqrt[${S}]{${S}}`)],
      ],
      [
        [b("Superscript", "#@^{#?}", `${S}^{${S}}`)],
        [b("Subscript", "#@_{#?}", `${S}_{${S}}`)],
      ],
      [
        [b("Round brackets", "\\left(#@\\right)", `(${S})`), b("Square brackets", "\\left[#@\\right]", `[${S}]`)],
        [b("Absolute value", "\\left|#@\\right|", `|${S}|`), b("Curly brackets", "\\left\\lbrace #@\\right\\rbrace", `\\{${S}\\}`)],
      ],
      [
        [y("Plus", "+"), y("Divide (slash)", "/")],
        [y("Times", "\\times"), y("Plus or minus", "\\pm")],
        [y("Minus", "-"), y("Divide", "\\div")],
      ],
      [
        [y("Greater than or equal", "\\geq"), y("Less than or equal", "\\leq")],
        [y("Element of", "\\in"), y("Subset", "\\subset")],
        [y("Union", "\\cup"), y("Intersection", "\\cap")],
      ],
      [
        [y("Empty set", "\\varnothing")],
        [y("Infinity", "\\infty")],
        [y("Pi", "\\pi")],
      ],
    ],
  },
  {
    id: "symbols",
    label: "\\in\\infty",
    tip: "Symbols",
    groups: [
      [[y("Empty set", "\\varnothing")]],
      [
        [y("Plus", "+"), y("Times", "\\times"), y("Dot", "\\cdot")],
        [y("Minus", "-"), y("Divide", "\\div"), y("Slash", "/")],
        [y("Plus or minus", "\\pm"), y("Asterisk", "\\ast"), y("Circle", "\\circ")],
      ],
      [
        [y("Pi", "\\pi"), y("Partial", "\\partial"), y("Degree", "^{\\circ}")],
        [y("Infinity", "\\infty"), y("Delta", "\\Delta"), y("Prime", "'")],
        [y("Slashed O", "\\emptyset"), y("Nabla", "\\nabla"), y("Double prime", "''")],
      ],
      [
        [y("Equals", "="), y("Identical", "\\equiv")],
        [y("Similar", "\\sim"), y("Approximately", "\\approx")],
        [y("Asymptotically equal", "\\simeq"), y("Congruent", "\\cong")],
      ],
      [
        [y("Greater than", ">"), y("Less than", "<")],
        [y("Greater or equal", "\\geq"), y("Less or equal", "\\leq")],
        [y("Slanted greater or equal", "\\geqslant"), y("Slanted less or equal", "\\leqslant")],
      ],
      [
        [y("Element of", "\\in"), y("Contains", "\\ni")],
        [y("Union", "\\cup"), y("Intersection", "\\cap")],
        [y("Subset", "\\subset"), y("Superset", "\\supset")],
      ],
      [
        [y("And", "\\wedge"), y("Or", "\\vee")],
        [y("Not", "\\neg"), y("For all", "\\forall")],
        [y("There exists", "\\exists"), y("Does not exist", "\\nexists")],
      ],
      [
        [y("Angle", "\\angle")],
        [y("Parallel", "\\parallel")],
        [y("Perpendicular", "\\perp")],
      ],
      [
        [y("Square", "\\square"), y("Circled plus", "\\oplus")],
        [y("Triangle", "\\triangle"), y("Circled times", "\\otimes")],
        [y("Circle", "\\bigcirc"), y("Circled dot", "\\odot")],
      ],
    ],
  },
  {
    id: "arrows",
    label: "\\to\\ddots",
    tip: "Arrows and dots",
    groups: [
      [
        [y("Left arrow", "\\leftarrow"), y("Right arrow", "\\rightarrow"), y("Left right arrow", "\\leftrightarrow")],
        [y("Double left arrow", "\\Leftarrow"), y("Double right arrow", "\\Rightarrow"), y("Double left right arrow", "\\Leftrightarrow")],
        [y("Long maps to", "\\longmapsto"), y("Maps to", "\\mapsto")],
      ],
      [
        [y("Vertical dots", "\\vdots"), b("Diagonal dots up", "\\iddots", "\\mathinner{\\cdot^{\\cdot^{\\cdot}}}")],
        [y("Low dots", "\\ldots"), y("Diagonal dots down", "\\ddots")],
        [y("Centre dots", "\\cdots")],
      ],
      [[y("Hyphen", "-")], [y("En dash", "–")], [y("Em dash", "—")]],
      [
        [b("Arrow with label above", "\\xrightarrow{#?}", `\\xrightarrow{${S}}`), b("Arrow with label", "\\xrightarrow[#?]{#?}", `\\xrightarrow[${S}]{${S}}`), b("Arrow over expression", "\\overrightarrow{#@}", `\\overrightarrow{${S}}`)],
        [b("Left arrow with label above", "\\xleftarrow{#?}", `\\xleftarrow{${S}}`), b("Left arrow with labels", "\\xleftarrow[#?]{#?}", `\\xleftarrow[${S}]{${S}}`), b("Left arrow over expression", "\\overleftarrow{#@}", `\\overleftarrow{${S}}`)],
      ],
      [
        [b("Vector", "\\vec{#@}", `\\vec{${S}}`), b("Arrow both ways", "\\overleftrightarrow{#@}", `\\overleftrightarrow{${S}}`)],
        [b("Vector below", "\\underrightarrow{#@}", `\\underrightarrow{${S}}`), b("Bar", "\\overline{#@}", `\\overline{${S}}`)],
      ],
    ],
  },
  {
    id: "greek",
    label: "\\alpha\\ \\Omega",
    tip: "Greek letters and special sets",
    groups: [
      [
        [y("alpha", "\\alpha"), y("beta", "\\beta"), y("gamma", "\\gamma"), y("delta", "\\delta"), y("epsilon", "\\epsilon"), y("zeta", "\\zeta"), y("eta", "\\eta"), y("theta", "\\theta"), y("vartheta", "\\vartheta"), y("iota", "\\iota")],
        [y("kappa", "\\kappa"), y("lambda", "\\lambda"), y("mu", "\\mu"), y("nu", "\\nu"), y("xi", "\\xi"), y("omicron", "o"), y("pi", "\\pi"), y("varpi", "\\varpi"), y("rho", "\\rho"), y("final sigma", "\\varsigma")],
        [y("sigma", "\\sigma"), y("tau", "\\tau"), y("upsilon", "\\upsilon"), y("phi", "\\varphi"), y("phi (alt)", "\\phi"), y("chi", "\\chi"), y("psi", "\\psi"), y("omega", "\\omega")],
      ],
      [
        [y("Gamma", "\\Gamma"), y("Delta", "\\Delta"), y("Theta", "\\Theta"), y("Lambda", "\\Lambda"), y("Xi", "\\Xi")],
        [y("Pi", "\\Pi"), y("Sigma", "\\Sigma"), y("Phi", "\\Phi"), y("Psi", "\\Psi"), y("Omega", "\\Omega")],
      ],
      [
        [y("Natural numbers", "\\mathbb{N}"), y("Integers", "\\mathbb{Z}")],
        [y("Rational numbers", "\\mathbb{Q}"), y("Complex numbers", "\\mathbb{C}")],
        [y("Real numbers", "\\mathbb{R}"), y("Primes", "\\mathbb{P}")],
      ],
      [
        [y("Fraktur A", "\\mathfrak{A}"), y("Script A", "\\mathcal{A}")],
        [y("Fraktur B", "\\mathfrak{B}"), y("Script B", "\\mathcal{B}")],
        [y("Fraktur C", "\\mathfrak{C}"), y("Script L", "\\mathcal{L}")],
      ],
    ],
  },
  {
    id: "matrices",
    label: "\\left[\\begin{smallmatrix}\\cdot&\\cdot\\\\\\cdot&\\cdot\\end{smallmatrix}\\right]",
    tip: "Matrices and brackets",
    groups: [
      [
        [b("2×2 matrix", "\\begin{pmatrix}#?&#?\\\\#?&#?\\end{pmatrix}", `\\begin{pmatrix}${S}&${S}\\\\${S}&${S}\\end{pmatrix}`), b("3×3 matrix", "\\begin{pmatrix}#?&#?&#?\\\\#?&#?&#?\\\\#?&#?&#?\\end{pmatrix}", "\\begin{pmatrix}\\cdot&\\cdot&\\cdot\\\\\\cdot&\\cdot&\\cdot\\\\\\cdot&\\cdot&\\cdot\\end{pmatrix}")],
        [b("Square-bracket matrix", "\\begin{bmatrix}#?&#?\\\\#?&#?\\end{bmatrix}", `\\begin{bmatrix}${S}&${S}\\\\${S}&${S}\\end{bmatrix}`), b("Determinant", "\\begin{vmatrix}#?&#?\\\\#?&#?\\end{vmatrix}", `\\begin{vmatrix}${S}&${S}\\\\${S}&${S}\\end{vmatrix}`)],
      ],
      [
        [b("Column vector", "\\begin{pmatrix}#?\\\\#?\\end{pmatrix}", `\\begin{pmatrix}${S}\\\\${S}\\end{pmatrix}`), b("3-D column vector", "\\begin{pmatrix}#?\\\\#?\\\\#?\\end{pmatrix}", `\\begin{pmatrix}${S}\\\\${S}\\\\${S}\\end{pmatrix}`)],
        [b("Column (square)", "\\begin{bmatrix}#?\\\\#?\\end{bmatrix}", `\\begin{bmatrix}${S}\\\\${S}\\end{bmatrix}`), b("Row vector", "\\begin{pmatrix}#?&#?&#?\\end{pmatrix}", `\\begin{pmatrix}${S}&${S}&${S}\\end{pmatrix}`)],
      ],
      [
        [b("Piecewise (2 cases)", "\\begin{cases}#?&#?\\\\#?&#?\\end{cases}", `\\begin{cases}${S}&${S}\\\\${S}&${S}\\end{cases}`), b("Piecewise (3 cases)", "\\begin{cases}#?&#?\\\\#?&#?\\\\#?&#?\\end{cases}", `\\begin{cases}${S}&${S}\\\\${S}&${S}\\\\${S}&${S}\\end{cases}`)],
        [b("Simultaneous equations", "\\begin{cases}#?\\\\#?\\end{cases}", `\\begin{cases}${S}\\\\${S}\\end{cases}`), b("Aligned equations", "\\begin{aligned}#?&=#?\\\\#?&=#?\\end{aligned}", `\\begin{aligned}${S}&=${S}\\\\${S}&=${S}\\end{aligned}`)],
      ],
      [
        [y("Vertical dots", "\\vdots"), b("Diagonal dots up", "\\iddots", "\\mathinner{\\cdot^{\\cdot^{\\cdot}}}")],
        [y("Horizontal dots", "\\cdots"), y("Diagonal dots down", "\\ddots")],
      ],
      [
        [b("Long division", "\\overline{)#?}", `\\overline{)${S}}`)],
        [b("Binomial", "\\binom{#?}{#?}", `\\binom{${S}}{${S}}`)],
      ],
    ],
  },
  {
    id: "layout",
    label: "\\square^{\\square}_{\\square}",
    tip: "Fractions, roots and scripts",
    groups: [
      [
        [b("Fraction", "\\frac{#@}{#?}", `\\tfrac{${S}}{${S}}`), b("Small fraction", "\\tfrac{#@}{#?}", `\\tfrac{\\scriptstyle ${S}}{\\scriptstyle ${S}}`)],
        [b("Mixed number", "#?\\frac{#?}{#?}", `${S}\\tfrac{${S}}{${S}}`), b("Percent", "#?\\%", `${S}\\%`)],
      ],
      [
        [b("Square root", "\\sqrt{#@}", `\\sqrt{${S}}`)],
        [b("nth root", "\\sqrt[#?]{#@}", `\\sqrt[${S}]{${S}}`)],
      ],
      [
        [b("Superscript", "#@^{#?}", `${S}^{${S}}`), b("Sub and superscript", "#@_{#?}^{#?}", `${S}_{${S}}^{${S}}`), b("Subscript", "#@_{#?}", `${S}_{${S}}`)],
        [b("Prescript", "{}^{#?}_{#?}#?", `{}^{${S}}_{${S}}${S}`), b("Squared", "#@^{2}", `${S}^2`), b("Cubed", "#@^{3}", `${S}^3`)],
      ],
      [
        [b("Stacked above", "\\overset{#?}{#@}", `\\overset{${S}}{${S}}`)],
        [b("Stacked below", "\\underset{#?}{#@}", `\\underset{${S}}{${S}}`)],
      ],
      [
        [b("Overbrace", "\\overbrace{#@}^{#?}", `\\overbrace{${S}}^{${S}}`), b("Underbrace", "\\underbrace{#@}_{#?}", `\\underbrace{${S}}_{${S}}`)],
        [b("Overline", "\\overline{#@}", `\\overline{${S}}`), b("Underline", "\\underline{#@}", `\\underline{${S}}`)],
      ],
      [
        [b("Binomial", "\\binom{#?}{#?}", `\\binom{${S}}{${S}}`), b("Large operator box", "\\boxed{#@}", `\\boxed{${S}}`)],
        [b("Two terms", "#? \\quad #?", `${S}\\;${S}`), b("Three terms", "#? \\quad #? \\quad #?", `${S}\\,${S}\\,${S}`)],
      ],
    ],
  },
  {
    id: "fences",
    label: "(\\square)\\ \\hat{\\square}",
    tip: "Brackets, hats and decorations",
    groups: [
      [
        [b("Round brackets", "\\left(#@\\right)", `(${S})`), b("Absolute value", "\\left|#@\\right|", `|${S}|`), b("Angle brackets", "\\left\\langle #@\\right\\rangle", `\\langle ${S}\\rangle`)],
        [b("Square brackets", "\\left[#@\\right]", `[${S}]`), b("Norm", "\\left\\Vert #@\\right\\Vert", `\\Vert ${S}\\Vert`), b("Curly brackets", "\\left\\lbrace #@\\right\\rbrace", `\\{${S}\\}`)],
      ],
      [
        [b("Floor", "\\left\\lfloor #@\\right\\rfloor", `\\lfloor ${S}\\rfloor`), b("Ceiling", "\\left\\lceil #@\\right\\rceil", `\\lceil ${S}\\rceil`)],
        [b("Half-open interval [a,b)", "\\left[#?,#?\\right)", `[${S},${S})`), b("Open interval (a,b)", "\\left(#?,#?\\right)", `(${S},${S})`)],
      ],
      [
        [b("Hat", "\\hat{#@}", `\\hat{${S}}`), b("Wide hat", "\\widehat{#@}", `\\widehat{${S}}`)],
        [b("Hat below", "\\underline{#@}", `\\underline{${S}}`), b("Tilde", "\\tilde{#@}", `\\tilde{${S}}`)],
      ],
      [
        [b("Vector", "\\vec{#@}", `\\vec{${S}}`), b("Double dot", "\\ddot{#@}", `\\ddot{${S}}`), b("Dot", "\\dot{#@}", `\\dot{${S}}`)],
        [b("Bar", "\\bar{#@}", `\\bar{${S}}`), b("Overline", "\\overline{#@}", `\\overline{${S}}`), b("Arrow", "\\overrightarrow{#@}", `\\overrightarrow{${S}}`)],
      ],
      [
        [b("Box", "\\boxed{#@}", `\\boxed{${S}}`), b("Circle", "\\enclose{circle}{#@}", `\\bigcirc`)],
        [b("Strike through", "\\cancel{#@}", `\\cancel{${S}}`), b("Cross out", "\\xcancel{#@}", `\\xcancel{${S}}`)],
      ],
    ],
  },
  {
    id: "operators",
    label: "\\Sigma\\ \\cup",
    tip: "Sums, products and set operators",
    groups: [
      [
        [b("Sum with limits", "\\sum_{#?}^{#?}#?", `\\sum_{${S}}^{${S}}`), b("Sum (limits below)", "\\sum_{#?}#?", `\\sum_{${S}}`), b("Sum", "\\sum #?", "\\sum")],
        [b("Product with limits", "\\prod_{#?}^{#?}#?", `\\prod_{${S}}^{${S}}`), b("Product (limits below)", "\\prod_{#?}#?", `\\prod_{${S}}`), b("Product", "\\prod #?", "\\prod")],
      ],
      [
        [b("Coproduct", "\\coprod_{#?}^{#?}#?", `\\coprod_{${S}}^{${S}}`)],
        [b("Big square cup", "\\bigsqcup_{#?}#?", `\\bigsqcup_{${S}}`)],
      ],
      [
        [b("Intersection with limits", "\\bigcap_{#?}^{#?}#?", `\\bigcap_{${S}}^{${S}}`), b("Big intersection", "\\bigcap_{#?}#?", `\\bigcap_{${S}}`)],
        [b("Union with limits", "\\bigcup_{#?}^{#?}#?", `\\bigcup_{${S}}^{${S}}`), b("Big union", "\\bigcup_{#?}#?", `\\bigcup_{${S}}`)],
      ],
      [
        [y("Intersection", "\\cap")],
        [y("Union", "\\cup")],
      ],
    ],
  },
  {
    id: "calculus",
    label: "\\int^{\\square}\\ \\lim",
    tip: "Calculus, limits and functions",
    groups: [
      [
        [b("Definite integral", "\\int_{#?}^{#?}#?", `\\int_{${S}}^{${S}}`), b("Definite integral with dx", "\\int_{#?}^{#?}#?\\,d#?", `\\int_{${S}}^{${S}}\\!${S}d${S}`)],
        [b("Indefinite integral", "\\int #?", "\\int"), b("Indefinite integral with dx", "\\int #?\\,d#?", `\\int\\! ${S}d${S}`)],
      ],
      [
        [y("d", "d"), b("Derivative", "\\frac{d#?}{d#?}", `\\tfrac{d${S}}{d${S}}`)],
        [y("Partial", "\\partial"), b("Partial derivative", "\\frac{\\partial #?}{\\partial #?}", `\\tfrac{\\partial ${S}}{\\partial ${S}}`)],
      ],
      [
        [b("Limit to infinity", "\\lim_{#?\\to\\infty}#?", `\\underset{${S}\\to\\infty}{\\lim}`)],
        [b("Limit", "\\lim_{#?}#?", `\\underset{${S}}{\\lim}`)],
      ],
      [
        [b("Curl", "\\nabla\\times #?", "\\nabla\\!\\times"), b("Gradient", "\\nabla #?", "\\nabla")],
        [b("Divergence", "\\nabla\\cdot #?", "\\nabla\\!\\cdot"), y("Laplacian", "\\Delta")],
      ],
      [
        [y("Integral", "\\int"), y("Double integral", "\\iint")],
        [y("Contour integral", "\\oint"), y("Triple integral", "\\iiint")],
      ],
      [
        [y("sin", "\\sin"), y("cos", "\\cos"), y("tan", "\\tan")],
        [y("log", "\\log"), b("log base", "\\log_{#?}#?", `\\log_{${S}}`), y("ln", "\\ln")],
      ],
    ],
  },
  {
    id: "chem",
    label: "\\rightleftharpoons",
    tip: "Chemistry and units",
    accent: true,
    groups: [
      [
        [y("Reaction arrow", "\\longrightarrow"), y("Equilibrium", "\\rightleftharpoons")],
        [b("Arrow with conditions", "\\xrightarrow{#?}", `\\xrightarrow{${S}}`), y("Reversible arrow", "\\leftrightarrow")],
      ],
      [
        [b("Subscript (atoms)", "_{#?}", `\\mathrm{X}_{${S}}`), b("Charge", "^{#?}", `\\mathrm{X}^{${S}}`)],
        [b("Positive ion", "^{+}", "\\mathrm{X}^{+}"), b("Negative ion", "^{-}", "\\mathrm{X}^{-}")],
      ],
      [
        [y("Solid", "\\text{(s)}"), y("Liquid", "\\text{(l)}")],
        [y("Gas", "\\text{(g)}"), y("Aqueous", "\\text{(aq)}")],
      ],
      [
        [y("Delta (heat)", "\\Delta"), y("Degrees", "^{\\circ}")],
        [y("Celsius", "^{\\circ}\\text{C}"), b("Unit (text)", "\\text{#?}", `\\text{${S}}`)],
      ],
      [
        [b("Moles", "\\text{mol}"), b("Per mole", "\\text{ mol}^{-1}")],
        [b("g per mol", "\\text{ g mol}^{-1}"), b("mol per dm cubed", "\\text{ mol dm}^{-3}")],
      ],
    ],
  },
];
