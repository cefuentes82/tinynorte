"""La vara del oído aplicada al SKILL.md real: nada que un lector de pantalla lea mal."""
import tempfile
import unittest
from pathlib import Path

from ayudas import RAIZ_REPO, construir_plugin_bueno
from validar import (_lineas_frontmatter, problemas_de_oido, problemas_oido_bitacora,
                     problemas_oido_plugin, validar)

SKILL = RAIZ_REPO / "tinynorte" / "skills" / "tinynorte" / "SKILL.md"
README = RAIZ_REPO / "tinynorte" / "README.md"
REFS = RAIZ_REPO / "tinynorte" / "skills" / "tinynorte" / "references"


def _leer(nombre):
    return (REFS / nombre).read_text(encoding="utf-8")


class TestOidoReal(unittest.TestCase):
    def test_skill_se_oye_bien(self):
        texto = SKILL.read_text(encoding="utf-8")
        fm = _lineas_frontmatter(texto)
        # Se conserva la numeración: el frontmatter se vacía, no se quita.
        cuerpo = "\n" * (len(fm) + 2) + "\n".join(texto.splitlines()[len(fm) + 2:]) if fm is not None else texto
        self.assertEqual(problemas_de_oido(cuerpo, "SKILL.md"), [])

    def test_bitacora_se_oye_bien(self):
        self.assertEqual(problemas_oido_bitacora(_leer("bitacora.md")), [])

    def test_referencias_se_oyen_bien(self):
        for nombre in ("conceptos.md", "donde-corre.md"):
            with self.subTest(nombre):
                self.assertEqual(problemas_de_oido(_leer(nombre), nombre), [])

    def test_pidelo_con_tus_palabras(self):
        frases = ("basta con pedirlo con tus palabras", "just ask in your own words",
                  "直接用你自己的话说出需求即可")
        for nombre in ("bitacora.md", "conceptos.md"):
            texto = _leer(nombre)
            for frase in frases:
                with self.subTest(nombre=nombre, frase=frase):
                    self.assertIn(frase, texto)

    def test_conector_es_la_llave_de_un_cuarto(self):
        texto = _leer("conceptos.md")
        for frase in ("solo a ese cuarto", "one room", "一个房间的钥匙"):
            with self.subTest(frase):
                self.assertIn(frase, texto)

    def test_donde_corre_sin_posicion_ni_color(self):
        texto = _leer("donde-corre.md").lower()
        for palabra in ("grises", "están arriba", "de arriba", "de abajo", "grayed",
                        "greyed", "above", "below", "灰色", "灰显", "上面", "上方", "下面",
                        "下方"):
            with self.subTest(palabra):
                self.assertNotIn(palabra, texto)

    def test_readme_se_oye_bien(self):
        self.assertEqual(problemas_de_oido(README.read_text(encoding="utf-8"), "README.md"), [])

    def test_readme_sin_posicion_ni_color(self):
        texto = README.read_text(encoding="utf-8").lower()
        for palabra in ("grises", "están arriba", "de arriba", "de abajo", "grayed",
                        "greyed", "above", "below", "灰色", "灰显", "上面", "上方", "下面",
                        "下方"):
            with self.subTest(palabra):
                self.assertNotIn(palabra, texto)

    def test_la_vara_del_plugin_junta_todo_y_ve_lo_malo(self):
        self.assertEqual(problemas_oido_plugin(RAIZ_REPO / "tinynorte"), [])
        with tempfile.TemporaryDirectory() as t:
            plugin = construir_plugin_bueno(Path(t))
            self.assertEqual(problemas_oido_plugin(plugin), [])  # control: el bueno pasa
            refs = plugin / "skills" / "tinynorte" / "references"
            malos = {plugin / "skills" / "tinynorte" / "SKILL.md": "Mira 2026-11-17.",
                     refs / "conceptos.md": "Ve a https://x.org/a",
                     refs / "donde-corre.md": "Antes → después.",
                     refs / "bitacora.md": "- Qué cambió: Abre Plugins > Todo."}
            for f, mal in malos.items():
                with self.subTest(f.name):
                    original = f.read_text(encoding="utf-8")
                    f.write_text(original + "\n" + mal + "\n", encoding="utf-8")
                    self.assertTrue(any(f.name in p for p in problemas_oido_plugin(plugin)))
                    self.assertEqual(len(problemas_oido_plugin(plugin)), 1)
                    f.write_text(original, encoding="utf-8")
            # El README es de problemas_readme: una sola vez, sin duplicar en el plugin.
            readme = plugin / "README.md"
            readme.write_text(readme.read_text(encoding="utf-8") + "\nAbre Plugins > Todo.\n",
                              encoding="utf-8")
            self.assertEqual(problemas_oido_plugin(plugin), [])
            planta = [p for p in validar(plugin) if "ruta" in p]
            self.assertEqual(len(planta), 1, planta)
            self.assertTrue(planta[0].startswith("readme:"))


if __name__ == "__main__":
    unittest.main()
