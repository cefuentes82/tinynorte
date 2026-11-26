import tempfile
import unittest
from pathlib import Path

from ayudas import construir_plugin_bueno, escribir_manifiesto
from validar import (colisiones_por_mayusculas, problemas_privacidad,
                             problemas_estructura, validar)


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.p = construir_plugin_bueno(Path(self._tmp.name))

    def escribir(self, rel, contenido="x"):
        f = self.p / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(contenido, encoding="utf-8")
        return f

    def assertProblema(self, problemas, texto):
        self.assertTrue(any(texto in x for x in problemas),
                        f"{texto!r} no está en {problemas}")


class TestManifiesto(Base):
    def test_plugin_bueno_no_tiene_problemas(self):
        self.assertEqual(validar(self.p), [])
        self.assertEqual(validar(self.p, para_enviar=True), [])

    def test_nombre_debe_ser_tinynorte(self):
        escribir_manifiesto(self.p, name="Tinynorte")
        self.assertProblema(validar(self.p), "name")

    def test_version_semver(self):
        escribir_manifiesto(self.p, version="0.1")
        self.assertProblema(validar(self.p), "version")

    def test_manifiesto_ausente(self):
        (self.p / ".claude-plugin" / "plugin.json").unlink()
        self.assertProblema(validar(self.p), "manifiesto:")

    def test_manifiesto_con_json_invalido(self):
        (self.p / ".claude-plugin" / "plugin.json").write_text("{no json")
        self.assertProblema(validar(self.p), "manifiesto:")

    def test_para_enviar_exige_author_y_license(self):
        escribir_manifiesto(self.p, author=None)
        self.assertEqual(validar(self.p), [])
        self.assertProblema(validar(self.p, para_enviar=True), "author")
        escribir_manifiesto(self.p, license=None)
        self.assertProblema(validar(self.p, para_enviar=True), "license")
        self.escribir("LICENSE", "Apache License")
        self.assertFalse(any("license" in x
                             for x in validar(self.p, para_enviar=True)))


class TestEstructura(Base):
    def test_rechaza_archivos_de_sistema(self):
        self.escribir("skills/tinynorte/.DS_Store")
        self.assertProblema(problemas_estructura(self.p), ".DS_Store")

    def test_rechaza_bin_en_la_raiz(self):
        self.escribir("bin/x")
        self.assertProblema(problemas_estructura(self.p), "bin")

    def test_rechaza_hooks_agents_y_mcp_en_la_raiz(self):
        for rel in ("hooks/x", "agents/x.md", ".mcp.json"):
            with self.subTest(rel=rel):
                f = self.escribir(rel)
                self.assertProblema(problemas_estructura(self.p),
                                    rel.split("/")[0])
                f.unlink()

    def test_rechaza_nombres_invalidos_en_windows(self):
        for nombre in ("con.md", "a:b.md", "fin."):
            with self.subTest(nombre=nombre):
                f = self.escribir(f"skills/tinynorte/{nombre}")
                self.assertProblema(problemas_estructura(self.p), nombre)
                f.unlink()

    def test_colisiones_por_mayusculas(self):
        self.assertEqual(colisiones_por_mayusculas(["a/B.md", "a/c.md"]), [])
        self.assertEqual(
            len(colisiones_por_mayusculas(["a/B.md", "a/b.md"])), 1)

    def test_rechaza_archivo_de_mas_de_5_mib(self):
        f = self.p / "skills" / "tinynorte" / "grande.bin"
        f.write_bytes(b"0" * (5 * 1024 * 1024))
        self.assertProblema(problemas_estructura(self.p), "grande.bin")

    def test_ignora_evals_results(self):
        f = self.p / "evals" / "results" / "r.json"
        f.parent.mkdir(parents=True)
        f.write_bytes(b"10.116.213.253 " + b"0" * (6 * 1024 * 1024))
        self.assertEqual(validar(self.p), [])


class TestPrivacidad(Base):
    def test_privacidad_rechaza_correo_ip_privada_y_rutas_de_casa(self):
        casos = ["x@y.com", "10.116.213.253", "192.168.164.112",
                 "/Users/alguien", "~/carpeta"]
        for i, texto in enumerate(casos):
            with self.subTest(texto=texto):
                f = self.escribir(f"skills/tinynorte/p{i}.md", f"hola {texto} fin")
                problemas = problemas_privacidad(self.p)
                self.assertEqual(len(problemas), 1, problemas)
                self.assertTrue(problemas[0].startswith("privacidad:"))
                f.unlink()

    def test_ip_privada_al_final_de_frase(self):
        for texto in ("ver 10.232.8.228.", "ver 192.168.164.112."):
            with self.subTest(texto=texto):
                f = self.escribir("skills/tinynorte/f.md", texto)
                self.assertEqual(len(problemas_privacidad(self.p)), 1)
                f.unlink()

    def test_version_no_es_ip(self):
        self.escribir("skills/tinynorte/v.md", "Claude Code 2.1.273 y 10.0.5")
        self.assertEqual(problemas_privacidad(self.p), [])


class TestLicenciaDelRepo(unittest.TestCase):
    RAIZ = Path(__file__).resolve().parent.parent

    def test_las_dos_copias_de_license_son_identicas_y_mit(self):
        a = self.RAIZ / "LICENSE"
        b = self.RAIZ / "tinynorte" / "LICENSE"
        self.assertTrue(a.is_file(), "falta LICENSE en la raíz")
        self.assertTrue(b.is_file(), "falta tinynorte/LICENSE")
        self.assertEqual(a.read_bytes(), b.read_bytes())
        renglones = a.read_text(encoding="utf-8").splitlines()
        self.assertEqual(renglones[0], "MIT License")
        self.assertIn("Copyright (c) 2026 cefuentes82", renglones)


if __name__ == "__main__":
    unittest.main()
