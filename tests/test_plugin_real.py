"""Pruebas sobre el plugin real: validar() en los dos modos, y las citas y fechas de sus graders.

Los graders de evals/ citan renglones («bitacora.md:79») y copian fechas de la bitácora
(«Vigente al:» y la fecha de consulta de cada «Fuentes:»). Si la bitácora cambia y un
grader no, la corrida de evals califica contra un dato viejo.
"""
import re
import unittest

from ayudas import RAIZ_REPO
from validar import VIGENTE, validar

PLUGIN = RAIZ_REPO / "tinynorte"
SKILL = PLUGIN / "skills" / "tinynorte"
CITABLES = {
    "SKILL.md": SKILL / "SKILL.md",
    "bitacora.md": SKILL / "references" / "bitacora.md",
    "conceptos.md": SKILL / "references" / "conceptos.md",
    "donde-corre.md": SKILL / "references" / "donde-corre.md",
}
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
# «archivo:N» o «archivo:N-M»; dentro de un paréntesis, «:N» sigue al último archivo nombrado.
CITA = re.compile(r"(bitacora\.md|conceptos\.md|donde-corre\.md|SKILL\.md)?:(\d+)(?:-(\d+))?")
CITA_SUELTA = re.compile(r"(?:bitacora|conceptos|donde-corre|SKILL)\.md:\d+(?:-\d+)?")
CONSULTADA = re.compile(r"\(consultadas? (\d{4}-\d{2}-\d{2})\)")
FUENTE_DE_VERDAD = re.compile(
    r"Fuente de verdad: los archivos de `skills/tinynorte/` del (\d{4}-\d{2}-\d{2})")
FECHA_LARGA = re.compile(r"su bitácora(?:, el| al) (\d{1,2} de [a-z]+ de \d{4})")
FECHA_DE_CONSULTA = re.compile(r"fecha de consulta, (\d{4}-\d{2}-\d{2})")


def citas(texto: str) -> set[tuple[str, int]]:
    """Los (archivo, renglón) que cita un texto."""
    trozos = re.findall(r"\(([^()]*)\)", texto) + CITA_SUELTA.findall(texto)
    out = set()
    for trozo in trozos:
        actual = None
        for m in CITA.finditer(trozo):
            actual = m.group(1) or actual
            if actual:
                a, b = int(m.group(2)), int(m.group(3) or m.group(2))
                out.update((actual, n) for n in range(a, b + 1))
    return out


def graders_con_juez() -> list:
    """Los criterios.md y hechos.md de evals/, sin lo generado en evals/results/."""
    resultados = PLUGIN / "evals" / "results"
    return sorted(p for p in (PLUGIN / "evals").glob("*/graders/*.md")
                  if p.name in ("criterios.md", "hechos.md") and resultados not in p.parents)


class TestPluginReal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lineas = {k: v.read_text(encoding="utf-8").split("\n")
                      for k, v in CITABLES.items()}
        cls.vigente = VIGENTE.search("\n".join(cls.lineas["bitacora.md"])).group(1)
        cls.graders = graders_con_juez()

    def test_validar_pasa_en_los_dos_modos(self):
        self.assertEqual(validar(PLUGIN), [])
        self.assertEqual(validar(PLUGIN, para_enviar=True), [])

    def test_el_lector_de_citas_entiende_el_formato(self):
        self.assertEqual(citas("(bitacora.md:76, :80; SKILL.md:28-29) y donde-corre.md:5"),
                         {("bitacora.md", 76), ("bitacora.md", 80), ("SKILL.md", 28),
                          ("SKILL.md", 29), ("donde-corre.md", 5)})
        self.assertEqual(citas("(por ejemplo, a las 10:30)"), set())

    def test_cada_cita_de_los_graders_existe(self):
        vistas = 0
        for g in self.graders:
            rel = g.relative_to(PLUGIN).as_posix()
            for archivo, n in sorted(citas(g.read_text(encoding="utf-8"))):
                vistas += 1
                lineas = self.lineas[archivo]
                with self.subTest(grader=rel, cita=f"{archivo}:{n}"):
                    self.assertTrue(1 <= n <= len(lineas) and lineas[n - 1].strip(),
                                    "el renglón citado no existe o está vacío")
        self.assertGreater(vistas, 0)  # control: el lector sí encontró citas

    def test_las_fechas_de_los_graders_siguen_a_la_bitacora(self):
        a, m, d = self.vigente.split("-")
        larga = f"{int(d)} de {MESES[int(m) - 1]} de {a}"
        vistas = {"Fuente de verdad": 0, "fecha larga": 0, "fecha de consulta": 0}
        for g in self.graders:
            rel = g.relative_to(PLUGIN).as_posix()
            texto = g.read_text(encoding="utf-8")
            for f in FUENTE_DE_VERDAD.findall(texto):
                vistas["Fuente de verdad"] += 1
                with self.subTest(grader=rel, fecha=f):
                    self.assertEqual(f, self.vigente)
            for f in FECHA_LARGA.findall(texto):
                vistas["fecha larga"] += 1
                with self.subTest(grader=rel, fecha=f):
                    self.assertEqual(f, larga)
            for renglon in texto.split("\n"):
                for f in FECHA_DE_CONSULTA.findall(renglon):
                    vistas["fecha de consulta"] += 1
                    citadas = set()
                    for archivo, n in citas(renglon):
                        if 1 <= n <= len(self.lineas[archivo]):
                            c = CONSULTADA.search(self.lineas[archivo][n - 1])
                            if c:
                                citadas.add(c.group(1))
                    with self.subTest(grader=rel, fecha=f, renglon=renglon[:60]):
                        self.assertEqual(citadas, {f})
        for tipo, n in vistas.items():
            with self.subTest(control=tipo):
                self.assertGreater(n, 0)  # control: cada patrón sí encontró fechas


if __name__ == "__main__":
    unittest.main()
