# Courtroom for Codex

Would a first-time customer understand why ten bulbs show up as one item in their cart? Give Codex a decision like this and ask for an independent review before changing the product.

This is a Codex adaptation of [Alex Chen’s court-skill](https://github.com/alexyc9381/court-skill), released under the original MIT license. It adds Codex orchestration instructions, separate directories for trials started in the same second and a regression test.

## Run a review

Copy SKILL.md, court.py and jurors.json into a trusted Codex skills directory named court. Use Python 3.9 or later. Start a fresh Codex session with subagents enabled and try this prompt in an empty working directory.

> $court --jury 3 Should our cart display both pack count and total units? Each pack contains ten bulbs. Our mobile checkout has limited space.

The two sides present their cases and respond to one another. Each juror votes independently. The judge summarizes the decision and what could change it. Check the evidence yourself before acting.

The Python clerk makes no API calls. Codex agents consume usage and receive case material. Use public or synthetic examples. Keep .court private. Running plan alone prints the job count without starting agents.

    python3 court.py plan --jury 3
    python3 test_runs.py

## Česky

Courtroom je úprava nástroje court-skill od Alexe Chena pro Codex. Hodí se třeba ve chvíli, kdy se rozhodujete, jestli v košíku zobrazit počet balení i celkový počet kusů.

Do složky court mezi dovednostmi Codexu zkopírujte SKILL.md, court.py a jurors.json. Potřebujete Python 3.9 nebo novější. V nové relaci s povolenými dílčími agenty zkuste v prázdné pracovní složce zadat následující otázku.

> $court --jury 3 Má košík ukazovat počet balení i kusů? Balení má deset kusů a na mobilu je málo místa.

Tři porotci znamenají celkem osm úloh pro agenty. Samotný Python pouze připravuje zadání a počítá hlasy. Agenti čerpají limit Codexu. Do zadání nevkládejte soukromá data. Výsledek najdete v souboru VERDICT.md ve složce daného případu uvnitř .court.
