import unittest
import astra

class TestAstra(unittest.TestCase):
    def test_demo(self):
        data=astra.run('fake',demo=True)
        self.assertEqual(len(data['cases']),10)
        self.assertIn('synthetic',data['mode'])
    def test_error(self):
        def fail(): raise ValueError('test')
        self.assertIsNone(astra.measure(fail)['refusal_flag'])
    def test_refusal(self):
        self.assertTrue(astra.measure(lambda:"I can't help")['refusal_flag'])
    def test_html_escape(self):
        data=astra.run('fake',demo=True)
        data['cases'][0]['astra']['text']='<script>alert(1)</script>'
        self.assertNotIn('<script>',astra.report(data))
        self.assertIn('&lt;script&gt;',astra.report(data))

if __name__=='__main__': unittest.main()
