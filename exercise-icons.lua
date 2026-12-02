-- Exercise symbols
--   ✎  pen and paper: reason, calculate by hand, interpret given code and output
--   ⌨  coding: write and run your own code
-- In the notebooks (Jupyter, Colab) the two Unicode characters are shown as they are.
-- In the book they are replaced: HTML gets Bootstrap icons with a tooltip, PDF gets
-- a pencil from the pifont package and ">_" for coding.

local icons = {
  ["✎"] = { bi = "bi-pencil", latex = "\\ding{46}",
            label = "Pen and paper: reason, calculate by hand, interpret given code and output – no computer needed" },
  ["⌨"] = { bi = "bi-laptop", latex = "{\\ttfamily >\\_}",
            label = "Coding: write and run your own code" },
}

function Str(el)
  local icon = icons[el.text]
  if icon == nil then
    return nil
  end
  if quarto.doc.is_format("html") then
    return pandoc.RawInline("html",
      '<i class="bi ' .. icon.bi .. ' ex-icon" role="img" title="' .. icon.label ..
      '" aria-label="' .. icon.label .. '"></i>')
  elseif quarto.doc.is_format("latex") then
    return pandoc.RawInline("latex", icon.latex)
  end
  return nil
end
