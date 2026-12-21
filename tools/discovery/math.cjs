// Batch renderer. No user-supplied HTML or trusted TeX commands.
const katex = require("katex");
const input = JSON.parse(require("node:fs").readFileSync(0,"utf8"));
const macros = {"\\up":"\\operatorname{up}","\\one":"\\mathbf{1}","\\dist":"\\mathrm{dist}","\\At":"\\mathrm{At}","\\B":"\\mathcal B","\\Z":"\\mathbb{Z}", "\\Q":"\\mathbb{Q}", "\\R":"\\mathbb{R}", "\\F":"\\mathbb{F}", "\\C":"\\mathbb{C}", "\\N":"\\mathbb{N}", "\\Om":"\\Omega_P", "\\EZ":"\\mathrm{EZ}", "\\A":"\\mathcal A"};
process.stdout.write(JSON.stringify(input.map(([value,displayMode])=>{
  try {
    return katex.renderToString(value,{output:'mathml',displayMode,trust:false,strict:"ignore",macros:{...macros},maxExpand:500});
  } catch { return null; }
})));
