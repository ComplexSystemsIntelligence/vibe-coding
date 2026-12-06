--[[
tanulas.lua – a mikrotanulási egységek elemei (a dobozok.lua ELŐTT fut).

Kitölti a kérdésbankból és a modulleíróból (_shared/_gen/adatok.json, a prepare.py
készíti) az alábbi, a forrásban üresen hagyott dobozokat:

  kézikönyv:  .mittudsz   – a fejezet szakaszainak első („belépő”) kérdései, javaslattal
              .ellenorizd szakasz="sec-…"   – a szakasz 2–3. kérdése
              .ismetles szakaszok="sec-a sec-b" – korábbi szakaszok első kérdései
              .probald feladat="n"   – hivatkozás a gyakorlati útmutató n. feladatára
  gyakorlat:  .utvonal    – a tanulói útvonal (pipálható lépéslista)
              .feladatfej szakasz="sec-…" eredmeny="k" – „Épít: … · Igazolja: …”
              .naplo      – a tanulási napló állandó kérdései (+ a doboz saját tartalma)
  mindkettő:  [szöveg]{.allapot} – frissességi jelölés

HTML-ben a kérdések interaktívak (_shared/tanulas.html szkriptje), PDF-ben a kérdések
a dobozban, a válaszok a fejezet végén, „Megoldások” dobozban jelennek meg.
A dobozok keretét és feliratát a dobozok.lua adja.
]]

local ALAP = "https://complexsystemsintelligence.github.io/vibe-coding/"

local adat = nil
local function adatok()
  if adat then return adat end
  local konyvtar = (quarto and quarto.project and quarto.project.directory) or "."
  local f = io.open(konyvtar .. "/../_shared/_gen/adatok.json", "r")
  if not f then
    adat = { kerdesek = {}, fejezet_szakaszai = {}, modulok = {}, szakaszcimek = {} }
    return adat
  end
  local s = f:read("a"); f:close()
  adat = pandoc.json.decode(s, false)
  -- a JSON null értékei (pl. „mintamegoldas: null”) Lua-ban nil legyenek
  local function tisztit(t)
    if type(t) ~= "table" then return end
    for k, v in pairs(t) do
      if v == pandoc.json.null then t[k] = nil else tisztit(v) end
    end
  end
  tisztit(adat)
  return adat
end

local function egesz(x)
  local n = tonumber(x)
  if n == nil then return tostring(x or "") end
  return string.format("%d", math.floor(n + 0.5))
end

-- határozott névelő számnév elé: az 1., az 5., az 50–59., a többi elé a
local function nevelo(x)
  local n = tonumber(x) or 0
  if n == 1 or n == 5 or (n >= 50 and n < 60) then return "az" end
  return "a"
end

local function is_latex() return quarto.doc.is_format("latex") end
local function is_html() return quarto.doc.is_format("html") end

local function fajlnev()
  local p = quarto.doc.input_file or ""
  return (p:match("([^/\\]+)%.qmd$") or "")
end
local function fejezetszam() return fajlnev():match("^(%d%d)") end
local function kotet()
  local d = (quarto and quarto.project and quarto.project.directory) or ""
  if d:match("gyakorlat$") then return "gyakorlat" end
  return "kezikonyv"
end

local function html_escape(s)
  return (tostring(s):gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

local function latex_escape(s)
  s = tostring(s)
  s = s:gsub("\\", "\\textbackslash{}")
  s = s:gsub("([%%#&_%$%{%}])", "\\%1")
  s = s:gsub("~", "\\textasciitilde{}")
  s = s:gsub("%^", "\\textasciicircum{}")
  return s
end

-- inline markdown (`kód`, *dőlt*) a kérdésszövegben
local function inline(s)
  local doc = pandoc.read(tostring(s), "markdown")
  if #doc.blocks == 0 then return pandoc.Inlines({}) end
  return pandoc.utils.blocks_to_inlines(doc.blocks)
end

local function raw_latex_inline(s)
  return (pandoc.write(pandoc.Pandoc({ pandoc.Plain(inline(s)) }), "latex"):gsub("\n$", ""))
end

----------------------------------------------------------------------------
-- PDF: a válaszok gyűjtése fejezetenként
local valaszok = {}
local kerdes_szamlalo = 0
local BETU = { "a", "b", "c", "d", "e", "f", "g", "h" }

local function valasz_szoveg(q)
  if q.tipus == "egy" then
    return BETU[(q.helyes or 0) + 1] .. ") " .. raw_latex_inline(q.valaszok[(q.helyes or 0) + 1])
  elseif q.tipus == "tobb" then
    local t = {}
    for _, i in ipairs(q.helyes or {}) do table.insert(t, BETU[i + 1] .. ")") end
    return table.concat(t, ", ")
  elseif q.tipus == "igaz" then
    return q.helyes and "igaz" or "hamis"
  elseif q.tipus == "par" then
    local t = {}
    for _, p in ipairs(q.parok or {}) do
      table.insert(t, raw_latex_inline(p[1]) .. " -- " .. raw_latex_inline(p[2]))
    end
    return table.concat(t, "; ")
  elseif q.tipus == "szam" then
    return latex_escape(tostring(q.valasz)) .. " " .. latex_escape(q.egyseg or "")
  end
  return ""
end

local function kerdesek_latex(lista)
  local b = {}
  for _, q in ipairs(lista) do
    kerdes_szamlalo = kerdes_szamlalo + 1
    local szam = "K" .. kerdes_szamlalo
    local szoveg = q.kerdes or q.allitas or ""
    local s = "\\par\\noindent\\textbf{" .. szam .. ".}~" .. raw_latex_inline(szoveg)
    if q.tipus == "igaz" then s = s .. " \\emph{(Igaz vagy hamis?)}" end
    if q.tipus == "tobb" then s = s .. " \\emph{(Több helyes válasz is lehet.)}" end
    table.insert(b, pandoc.RawBlock("latex", s))
    if q.tipus == "egy" or q.tipus == "tobb" then
      local t = {}
      for i, v in ipairs(q.valaszok or {}) do
        table.insert(t, "\\item[" .. BETU[i] .. ")] " .. raw_latex_inline(v))
      end
      table.insert(b, pandoc.RawBlock("latex",
        "\\begin{itemize}\\setlength\\itemsep{0pt}" .. table.concat(t, "\n") .. "\\end{itemize}"))
    elseif q.tipus == "par" then
      local t, jobb = {}, {}
      for i, p in ipairs(q.parok or {}) do
        table.insert(t, "\\item " .. raw_latex_inline(p[1]))
        table.insert(jobb, p[2])
      end
      table.sort(jobb)
      local jl = {}
      for _, j in ipairs(jobb) do table.insert(jl, raw_latex_inline(j)) end
      table.insert(b, pandoc.RawBlock("latex",
        "\\begin{itemize}\\setlength\\itemsep{0pt}" .. table.concat(t, "\n") .. "\\end{itemize}" ..
        "\\par\\noindent\\emph{Párok:} " .. table.concat(jl, "; ") .. "\\par"))
    end
    local m = valasz_szoveg(q)
    if q.magyarazat then m = m .. ". " .. raw_latex_inline(q.magyarazat) end
    table.insert(valaszok, "\\item[" .. szam .. ".] " .. m)
  end
  return b
end

local function megoldasok_blokk()
  if #valaszok == 0 then return nil end
  local s = "\\begin{pedoboz}{onell}{Megoldások a fejezet kérdéseihez}\\footnotesize"
    .. "\\begin{itemize}\\setlength\\itemsep{1pt}" .. table.concat(valaszok, "\n")
    .. "\\end{itemize}\\end{pedoboz}"
  valaszok = {}
  return pandoc.RawBlock("latex", s)
end

----------------------------------------------------------------------------
-- HTML: kvíz-adat a szkriptnek
local kviz_szamlalo = 0
local function kviz_html(mod, lista, extra)
  kviz_szamlalo = kviz_szamlalo + 1
  local azon = "kviz-" .. (fejezetszam() or "xx") .. "-" .. kviz_szamlalo
  local adatok_json = pandoc.json.encode(lista)
  local e = ""
  if extra then e = " data-extra='" .. html_escape(pandoc.json.encode(extra)) .. "'" end
  return pandoc.RawBlock("html", '<div class="kviz" data-mod="' .. mod .. '" id="' .. azon .. '"' .. e ..
    '><script type="application/json">' .. adatok_json:gsub("</", "<\\/") .. '</script>' ..
    '<noscript>A kérdések kitöltéséhez JavaScript szükséges.</noscript></div>')
end

-- a kérdés szövege HTML-ben (inline markdown → HTML)
local function html_inline(s)
  return (pandoc.write(pandoc.Pandoc({ pandoc.Plain(inline(s)) }), "html"):gsub("\n$", ""))
end

local function kerdes_html_elokeszit(q)
  local k = {}
  for kk, v in pairs(q) do k[kk] = v end
  if k.kerdes then k.kerdes = html_inline(k.kerdes) end
  if k.allitas then k.allitas = html_inline(k.allitas) end
  if k.magyarazat then k.magyarazat = html_inline(k.magyarazat) end
  if k.valaszok then
    local t = {}
    for i, v in ipairs(k.valaszok) do t[i] = html_inline(v) end
    k.valaszok = t
  end
  if k.parok then
    local t = {}
    for i, p in ipairs(k.parok) do t[i] = { html_inline(p[1]), html_inline(p[2]) } end
    k.parok = t
  end
  return k
end

local function kerdesblokk(mod, lista, extra)
  if #lista == 0 then
    return { pandoc.Para({ pandoc.Emph({ pandoc.Str("(A kérdések a kérdésbankból kerülnek ide.)") }) }) }
  end
  if is_html() then
    local h = {}
    for i, q in ipairs(lista) do h[i] = kerdes_html_elokeszit(q) end
    return { kviz_html(mod, h, extra) }
  elseif is_latex() then
    return kerdesek_latex(lista)
  else
    local b = {}
    for _, q in ipairs(lista) do
      table.insert(b, pandoc.Para(inline(q.kerdes or q.allitas or "")))
    end
    return b
  end
end

----------------------------------------------------------------------------
local function szakasz_kerdesei(sz) return (adatok().kerdesek or {})[sz] or {} end

local function link(szoveg, url)
  local l = pandoc.Link(inline(szoveg), url)
  if url:match("^https?://") then
    l.attributes["target"] = "_blank"; l.attributes["rel"] = "noopener"
  end
  return l
end

local function mittudsz(el)
  local nn = fejezetszam()
  local szak = (adatok().fejezet_szakaszai or {})[nn] or {}
  local lista, extra = {}, { szakaszok = {} }
  for _, sz in ipairs(szak) do
    local k = szakasz_kerdesei(sz)
    if k[1] then
      local q = {}
      for kk, v in pairs(k[1]) do q[kk] = v end
      table.insert(lista, q)
      local c = (adatok().szakaszcimek or {})[sz]
      table.insert(extra.szakaszok, { azon = sz, cim = c and c.cim or sz, sorszam = c and c.sorszam or 0 })
    end
  end
  local bev = pandoc.Para(inline(
    "Néhány kérdés a fejezet szakaszaiból. A válaszaid alapján megmutatjuk, melyik szakaszt futhatod át, és melyikkel érdemes alaposan foglalkozni."))
  if is_latex() then
    bev = pandoc.Para(inline("Néhány kérdés a fejezet szakaszaiból, mielőtt elkezded. Ahol bizonytalan vagy, azt a szakaszt olvasd alaposan. A válaszok a fejezet végén vannak."))
  end
  local b = { bev }
  for _, x in ipairs(kerdesblokk("belepo", lista, extra)) do table.insert(b, x) end
  if nn and fajlnev() ~= "" then
    table.insert(b, pandoc.Para({ pandoc.Strong({ pandoc.Str("Önálló") , pandoc.Space(), pandoc.Str("tanuláshoz:") }),
      pandoc.Space(), link("a fejezet tanulói útvonala a gyakorlati útmutatóban",
        ALAP .. "gyakorlat/laborok/" .. fajlnev() .. ".html#sec-labor-" .. nn),
      pandoc.Str(", "), link("óravázlat", ALAP .. "oktatas/oravazlat/" .. nn .. ".html"), pandoc.Str(".") }))
  end
  el.content = b
  return el
end

local function ellenorizd(el)
  local sz = el.attributes["szakasz"]
  local k = szakasz_kerdesei(sz)
  local lista = {}
  if #k >= 3 then lista = { k[2], k[3] }
  elseif #k == 2 then lista = { k[2] }
  elseif #k == 1 then lista = { k[1] } end
  el.content = kerdesblokk("ellenorizd", lista)
  return el
end

local function ismetles(el)
  local lista = {}
  for sz in (el.attributes["szakaszok"] or ""):gmatch("%S+") do
    local k = szakasz_kerdesei(sz)
    if k[1] then table.insert(lista, k[1]) end
  end
  local b = {}
  if not el.attributes["title"] then
    b = { pandoc.Para(inline("Kérdések a korábbi fejezetekből, amelyekre ez a fejezet épít. A rendszeres felidézés tartósabbá teszi a tudást.")) }
  end
  for _, x in ipairs(kerdesblokk("ismetles", lista)) do table.insert(b, x) end
  el.content = b
  return el
end

local function probald(el)
  local n = el.attributes["feladat"] or "1"
  local nn = fejezetszam() or "00"
  local url = ALAP .. "gyakorlat/laborok/" .. fajlnev() .. ".html#sec-labor-" .. nn .. "-" .. n
  local b = {}
  for _, x in ipairs(el.content) do table.insert(b, x) end
  table.insert(b, pandoc.Para({ link("Tovább a gyakorlati útmutató " .. n .. ". feladatára", url) }))
  el.content = b
  return el
end

local function modul()
  return (adatok().modulok or {})[fejezetszam() or ""] or {}
end

local function egyseg(sz)
  for _, e in ipairs(modul().egysegek or {}) do
    if e.szakasz == sz then return e end
  end
  return nil
end

local function feladatfej(el)
  local sz = el.attributes["szakasz"]
  local c = (adatok().szakaszcimek or {})[sz or ""]
  local inl = {}
  if c then
    local url = ALAP .. "kezikonyv/fejezetek/" .. c.fajl .. ".html#" .. sz
    table.insert(inl, pandoc.Strong({ pandoc.Str("Épít:") }))
    table.insert(inl, pandoc.Space())
    table.insert(inl, link("a kézikönyv " .. egesz(c.fejezet) .. "." .. egesz(c.sorszam) .. ". szakasza („" .. c.cim .. "”)", url))
  end
  local e = egyseg(sz)
  if e and e.eredmeny then
    if #inl > 0 then table.insert(inl, pandoc.Str(".")); table.insert(inl, pandoc.Space()) end
    table.insert(inl, pandoc.Strong({ pandoc.Str("Igazolja:") }))
    table.insert(inl, pandoc.Space())
    for _, x in ipairs(inline(e.eredmeny .. ".")) do table.insert(inl, x) end
  end
  if #inl == 0 then return pandoc.Null and {} or {} end
  el.content = { pandoc.Para(inl) }
  return el
end

local function utvonal(el)
  local m = modul()
  local nn = fejezetszam() or "00"
  local lepesek = {}  -- {szoveg, url}
  local cim = m.fejezet or fajlnev()
  for i, e in ipairs(m.egysegek or {}) do
    local c = (adatok().szakaszcimek or {})[e.szakasz or ""]
    local sc = (c and c.cim) or e.cim or ("" .. i .. ". szakasz")
    local hely = c and (egesz(c.fejezet) .. "." .. egesz(c.sorszam)) or (egesz(nn) .. "." .. i)
    table.insert(lepesek, { "Olvasd el a kézikönyv " .. hely .. ". szakaszát: " .. sc .. ", és válaszolj a végén az „Ellenőrizd magad” kérdésekre",
      ALAP .. "kezikonyv/fejezetek/" .. ((c and c.fajl) or cim) .. ".html#" .. (e.szakasz or "") })
    table.insert(lepesek, { "Oldd meg " .. nevelo(e.feladat or i) .. " " .. egesz(e.feladat or i) .. ". feladatot (alapfeladat; ha kedved van, a bővítő feladatot is)",
      "#sec-labor-" .. nn .. "-" .. egesz(e.feladat or i) })
  end
  if m.hibakereso then table.insert(lepesek, { "Találd meg a hibát", "#sec-labor-" .. nn .. "-hiba" }) end
  if m.osszegzo then table.insert(lepesek, { "Összegző feladat", "#sec-labor-" .. nn .. "-osszegzo" }) end
  table.insert(lepesek, { "Írd meg a tanulási naplót", "#sec-labor-" .. nn .. "-naplo" })
  table.insert(lepesek, { "Töltsd ki a fejezettesztet", ALAP .. "oktatas/tesztek/" .. nn .. ".html" })
  local bev = {}
  local s = "Ezen az úton haladva a fejezet minden része összeáll: olvasd el a szakaszt, ellenőrizd magad, majd gyakorold."
  if m.kiindulas then s = s .. " Kiinduló állapot: `" .. m.kiindulas .. "`" .. (m.mintamegoldas and (", mintamegoldás: `" .. m.mintamegoldas .. "`.") or ".") end
  table.insert(bev, pandoc.Para(inline(s)))
  if is_html() then
    local h = { '<ol class="utvonal" data-kulcs="utvonal-' .. nn .. '">' }
    for j, l in ipairs(lepesek) do
      local cel = l[2]:match("^https?://") and ' target="_blank" rel="noopener"' or ""
      table.insert(h, '<li><label><input type="checkbox" data-lepes="' .. j .. '"> ' ..
        html_inline(l[1]) .. '</label> <a href="' .. l[2] .. '"' .. cel .. '>Ugrás</a></li>')
    end
    table.insert(h, '</ol><div class="utvonal-allapot" aria-live="polite"></div>')
    table.insert(h, '<p class="utvonal-lab"><a href="' .. ALAP .. 'oktatas/oravazlat/' .. nn .. '.html" target="_blank" rel="noopener">Az óravázlat</a> ugyanezt a menetet mutatja az oktató szemszögéből. A pipák csak ebben a böngészőben tárolódnak.</p>')
    table.insert(bev, pandoc.RawBlock("html", table.concat(h, "\n")))
  else
    local items = {}
    for _, l in ipairs(lepesek) do table.insert(items, { pandoc.Plain(inline(l[1])) }) end
    table.insert(bev, pandoc.OrderedList(items))
  end
  el.content = bev
  return el
end

local function naplo(el)
  local nn = fejezetszam() or "00"
  local kerdes = {
    "Mit kértem az ágenstől, és mennyire volt pontos a kérésem?",
    "Hol tévedett vagy tért el az ágens, és miből vettem észre?",
    "Mit csinálnék legközelebb másképp?",
  }
  local b = { pandoc.Para(inline("Írd le röviden, néhány mondatban. A napló a vizsgaprojekt felelős-MI-nyilatkozatának alapja.")) }
  local items = {}
  for _, k in ipairs(kerdes) do table.insert(items, { pandoc.Plain(inline(k)) }) end
  for _, x in ipairs(el.content) do
    if x.t == "BulletList" or x.t == "OrderedList" then
      for _, it in ipairs(x.content) do table.insert(items, it) end
    else
      table.insert(b, x)
    end
  end
  table.insert(b, 2, pandoc.OrderedList(items))
  if is_html() then
    table.insert(b, pandoc.RawBlock("html",
      '<div class="naplo-mezo" data-kulcs="naplo-' .. nn .. '"><textarea rows="7" aria-label="Tanulási napló"></textarea>' ..
      '<div class="naplo-gombok"><button type="button" class="naplo-letolt">Letöltés szövegfájlként</button>' ..
      '<span class="naplo-allapot" aria-live="polite"></span></div></div>'))
  end
  el.content = b
  if el.identifier == "" then el.identifier = "sec-labor-" .. nn .. "-naplo" end
  return el
end

local KEZELO = {
  mittudsz = mittudsz, ellenorizd = ellenorizd, ismetles = ismetles, probald = probald,
  utvonal = utvonal, feladatfej = feladatfej, naplo = naplo,
}

local function div(el)
  for osztaly, f in pairs(KEZELO) do
    if el.classes:includes(osztaly) then return f(el) end
  end
end

local function span(el)
  if el.classes:includes("allapot") then
    local szoveg = pandoc.utils.stringify(el.content)
    if is_html() then
      return pandoc.RawInline("html", '<span class="allapot">' .. html_escape(szoveg) .. '</span>')
    elseif is_latex() then
      return pandoc.RawInline("latex", "{\\footnotesize\\color{peSzurke}[" .. latex_escape(szoveg) .. "]}")
    end
  end
end

function Pandoc(doc)
  local uj = {}
  local szuro = { Div = div, Span = span }
  for _, blk in ipairs(doc.blocks) do
    if blk.t == "Header" and blk.level == 1 and is_latex() then
      local m = megoldasok_blokk()
      if m then table.insert(uj, m) end
      kerdes_szamlalo = 0
    end
    local feldolgozott = pandoc.Blocks({ blk }):walk(szuro)
    for _, x in ipairs(feldolgozott) do table.insert(uj, x) end
  end
  if is_latex() then
    local m = megoldasok_blokk()
    if m then table.insert(uj, m) end
  end
  doc.blocks = uj
  return doc
end
