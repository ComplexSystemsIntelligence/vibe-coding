--[[
targymutato.lua – tárgymutató a PDF-kiadáshoz.

A fogalomtár (kezikonyv/fuggelek/e-szoszedet.qmd, definíciós lista) szakszavainak
félkövéren szedett előfordulásai (jellemzően a bevezetésük helye) \index{} bejegyzést
kapnak. A szólista a prepare.py által készített _shared/_gen/adatok.json „fogalmak” kulcsa.
A rendezési kulcsban az ékezetes betűk az alapbetű után sorolódnak (a makeindex bájtsorrendje miatt
egyszerűsített magyar rendezés). Csak LaTeX-kimenetre hat.
]]

local fogalmak = nil

local function betolt()
  if fogalmak then return fogalmak end
  fogalmak = {}
  local konyvtar = (quarto and quarto.project and quarto.project.directory) or "."
  local f = io.open(konyvtar .. "/../_shared/_gen/adatok.json", "r")
  if not f then return fogalmak end
  local d = pandoc.json.decode(f:read("a"), false); f:close()
  for _, t in ipairs(d.fogalmak or {}) do fogalmak[pandoc.text.lower(t)] = t end
  return fogalmak
end

local CSERE = { ["á"]="a~", ["é"]="e~", ["í"]="i~", ["ó"]="o~", ["ö"]="o~~", ["ő"]="o~~~",
  ["ú"]="u~", ["ü"]="u~~", ["ű"]="u~~~" }

local function rendkulcs(s)
  s = pandoc.text.lower(s)
  for k, v in pairs(CSERE) do s = s:gsub(k, v) end
  return (s:gsub("[^%w~ %-]", ""))
end

local function esc(s)
  s = s:gsub("\\", "\\textbackslash{}"):gsub("([%%#&_%$%{%}])", "\\%1")
  s = s:gsub("([!@|\"])", "\"%1")
  return s
end

function Strong(el)
  if not quarto.doc.is_format("latex") then return nil end
  local t = pandoc.utils.stringify(el):gsub("[:.,;]$", "")
  local kulcs = pandoc.text.lower(t)
  local f = betolt()[kulcs]
  if not f then return nil end
  return { el, pandoc.RawInline("latex", "\\index{" .. esc(rendkulcs(f)) .. "@" .. esc(f) .. "}") }
end
