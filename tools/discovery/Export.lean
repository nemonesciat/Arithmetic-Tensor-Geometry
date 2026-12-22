import Lean
import ATG

open Lean Elab Command Meta

-- Export only named declarations written in the project. Track project
-- dependencies from elaborated types and proof terms separately.
set_option maxHeartbeats 0 in
set_option pp.fullNames true in
run_cmd do
  let env ← getEnv
  let moduleNames := env.header.moduleNames
  let owner := fun (n : Name) => do
    let idx ← env.getModuleIdxFor? n
    let mod := moduleNames[idx.toNat]!
    if mod.getRoot == `ATG then some mod.toString else none
  let deps := fun (e : Expr) =>
    (e.getUsedConstants.filter fun n => (owner n).isSome).map (·.toString)
  let mut rows := #[]
  let mut names := #[]
  for mod in moduleNames, md in env.header.moduleData do
    if mod.getRoot == `ATG then names := names ++ md.constNames
  for n in names do
    let some ci := env.find? n | continue
    let some mod := owner n | continue
    if n.isInternal || isPrivateName n then continue
    let some rg ← findDeclarationRanges? n | continue
    let kind := match ci with
      | .thmInfo _ => "theorem"
      | .defnInfo _ => "definition"
      | .inductInfo _ => "inductive"
      | .opaqueInfo _ => "opaque"
      | .axiomInfo _ => "axiom"
      | _ => ""
    if kind.isEmpty then continue
    let ty ← liftTermElabM do pure (← ppExpr ci.type).pretty
    let axs ← collectAxioms n
    let body := match ci with
      | .thmInfo th => deps th.value
      | .defnInfo df => deps df.value
      | _ => #[]
    rows := rows.push <| Json.mkObj [
      ("name", toJson n.toString), ("module", toJson mod), ("kind", toJson kind),
      ("line", toJson rg.selectionRange.pos.line), ("end", toJson rg.range.endPos.line),
      ("type", toJson ty), ("type_refs", toJson (deps ci.type)),
      ("body_refs", toJson body), ("axioms", toJson (axs.map (·.toString)))]
  IO.FS.writeFile ".lake/atg-catalogue.json" (Json.arr rows).compress
