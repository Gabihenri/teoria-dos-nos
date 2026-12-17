import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_205_145set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7205",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7205Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(145,145),1-sum((144-r)*ah.C(145,r) for r in range(2,144)))
        self.assertEqual(ah.deficit(145,144),-sum((144-r)*ah.C(144,r) for r in range(2,144)))
    def test_delta_exact(self):
        expected=[
        -89053914914650596131804814230626055463485106953420880554507418313861950789762288786693320944659643005969726215176442,
        -69205425340305324126159506780311350559136374161202548537865068730841317436008439375848058401663469809252810497613723,
        -7423343183356876786295090979351297039479598418559330906235311739558128070025439800810547853139524325763646083121516,
        132685410492126948958393208195987236473200683673049087017805343122544882618638084303862389182738658642475646476050547,
        412902917843094600447769806546664303498561247856265922865886652846750903995965132513208263254495024578954231594394672,
        936327285409161561096085993607136040611456800662190384215353744341459027857868537294711247887787051334903744213206396]
        self.assertEqual([ah.delta(m) for m in range(429,435)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (429,430,431)))
        self.assertGreater(ah.delta(432),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(432,445):
            self.assertGreater(ah.delta(m+1)*ah.C(m,144),ah.delta(m)*ah.C(m+1,144))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(432),11090678776482190476895253346315108320644721714729581238509645778807987346332006121717813961085241593498712752342704322279927008864)
        with self.assertRaises(ValueError): ah.universal_bound(431)
if __name__=="__main__": unittest.main()
