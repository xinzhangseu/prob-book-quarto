-- A standalone section page supplies the book's second-level title in its h1.
-- Its body headings are third-level book headings, regardless of legacy source
-- syntax. Leave labelled theorem/callout titles inside blocks to Quarto.
function Pandoc(doc)
  local input = quarto.doc.input_file:gsub("\\", "/")
  if not (input:match("^chapter/[^/]+/[^/]+%.qmd$") or
          input:match("/chapter/[^/]+/[^/]+%.qmd$")) then
    return doc
  end

  for _, block in ipairs(doc.blocks) do
    if block.t == "Header" and block.level > 2 then
      block.level = 2
    end
  end
  return doc
end
