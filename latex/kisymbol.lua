-- kisymbol.lua — Pandoc-Lua-Filter
-- Kopfzeile einer Notiz, einmal direkt unter der H1:
--   **KI:** Claude Opus 5.5, überarbeitet von Claude Fable 5.2, von Jan Unger
--   gepromptet und korrigiert · **Version:** 2026-11-27
-- Der Absatz wird im PDF zur \kizeile (amr-notes-style.tex): eine Stufe
-- kleiner gesetzt, statt des fetten „KI:“ steht das Symbol \kisymbol (dunkler
-- Kreis mit „KI“). Die frühere Schreibweise „**KI-Nutzung:**“ wird genauso
-- gesetzt. In Obsidian bleibt die Zeile lesbar.
-- Geladen wird der Filter von callouts.lua (letzte Zeilen dort), das Makefile
-- braucht deshalb keinen eigenen Eintrag. Siehe BUILD-HINWEISE §18.
local marken = { ['KI:'] = true, ['KI-Nutzung:'] = true }

local function Para(el)
  local erstes = el.content[1]
  if FORMAT:match('latex') and erstes and erstes.t == 'Strong'
     and marken[pandoc.utils.stringify(erstes)] then
    local inhalt = pandoc.List(el.content)
    inhalt:remove(1)
    while inhalt[1] and inhalt[1].t == 'Space' do inhalt:remove(1) end
    -- Kein Zeilenumbruch vor dem Trennpunkt: „·“ bleibt am Zeilenende.
    for i = 2, #inhalt do
      if inhalt[i].t == 'Str' and inhalt[i].text == '·' and inhalt[i - 1].t == 'Space' then
        inhalt[i - 1] = pandoc.RawInline('latex', '~')
      end
    end
    inhalt:insert(1, pandoc.RawInline('latex', '\\kizeile{'))
    inhalt:insert(pandoc.RawInline('latex', '}'))
    return pandoc.Plain(inhalt)
  end
end

return { { Para = Para } }
