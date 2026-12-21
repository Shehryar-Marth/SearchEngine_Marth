import tempfile, pathlib, unittest
from Sourcecode import SearchIndex
class SearchTests(unittest.TestCase):
    def test_index_search_delete(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d)
            docs=root/"docs"
            docs.mkdir()
            f=docs/"network.txt"
            f.write_text("network TCP network",encoding="utf-8")
            (docs/"other.txt").write_text("apple",encoding="utf-8")
            index=SearchIndex(root/"index.json")
            index.update(docs)
            self.assertEqual(index.search("network")[0][0],str(f))
            self.assertEqual(index.search("missing"),[])
            f.unlink()
            index.update(docs)
            self.assertEqual(index.search("network"),[])
if __name__=="__main__": unittest.main()
