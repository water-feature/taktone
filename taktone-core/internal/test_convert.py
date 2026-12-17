import unittest
from convert import inject_serial6, merge, BASE, check_update_size


class SerialTests(unittest.TestCase):
    def section(self, n):
        self.assertEqual(n, 6)
        return bytes(0x528) + (0x43800).to_bytes(4, 'big') + bytes(1492-0x52c)

    def setUp(self):
        self.data = b'TKDN6' + bytes(3) + (2).to_bytes(4, 'big') + bytes(4096-12) + bytes([170, 1])

    def test_scoped_slot(self):
        report = {}
        image = b'TKDN6xxx' + self.data + b'TKDN6'
        result = inject_serial6(image, 8, len(image)-5, self, report)
        self.assertEqual(result[:8], image[:8])
        self.assertEqual(result[8+1504:], image[8+1504:])
        self.assertEqual(result[8+0x530:8+0x534], (2).to_bytes(4, 'big'))
        self.assertEqual(report['dn_serial6_injected']['offset'], 8)
        self.assertEqual(inject_serial6(image, 13, len(image)-5, self, {}), image)

    def test_reject_invalid(self):
        for data in (self.data[:12], self.data[:-1], self.data*2, b'x'+self.data,
                     self.data[:12]+b'x'+self.data[13:], self.data[:-2]+bytes(2),
                     self.data[:8]+bytes(4)+self.data[12:]):
            with self.assertRaisesRegex(ValueError, 'TKDN6'):
                inject_serial6(data + bytes(16), 0, len(data), self, {})


class ConversionTests(unittest.TestCase):
    def test_final_decoded_size_includes_preamble(self):
        check_update_size(0x200000 - 8)
        with self.assertRaisesRegex(ValueError, '2 MiB'):
            check_update_size(0x200000 - 7)

    def setUp(self):
        self.stock = bytes(256)
        self.core = bytearray(self.stock + b'payload')
        self.core[100:104] = b'hook'

    def test_preserves_disjoint_changes_and_core(self):
        mod = bytearray(self.stock)
        mod[10:14] = b'modd'
        result, report = merge(self.stock, mod, self.core)
        self.assertEqual(result[10:14], b'modd')
        self.assertEqual(result[100:104], b'hook')
        self.assertEqual(result[256:], b'payload')
        self.assertEqual(report['modified_bytes'], 4)

    def test_direct_and_context_conflicts(self):
        for at in (100, 99, 68, 135):
            with self.subTest(at=at):
                mod = bytearray(self.stock)
                mod[at] = 1
                image, report = merge(self.stock, mod, self.core)
                self.assertIsNone(image)
                self.assertTrue(report['conflicts'])

    def test_same_as_core_still_rejected(self):
        mod = bytearray(self.stock)
        mod[100:104] = b'hook'
        self.assertIsNone(merge(self.stock, mod, self.core)[0])

    def test_length_changes_rejected(self):
        for mod in (self.stock[:-1], self.stock+b'x'):
            with self.assertRaises(ValueError):
                merge(self.stock, mod, self.core)

    def test_ram_conflicts_and_exclusive_boundaries(self):
        for start, end in ((0x47BE0000, 0x47BE0010), (BASE+256, BASE+257)):
            self.assertIsNone(merge(self.stock, self.stock, self.core,
                                   [dict(start=start, end=end)])[0])
        self.assertIsNotNone(merge(self.stock, self.stock, self.core,
                                  [dict(start='0x47bdfff0', end='0x47be0000')])[0])
        with self.assertRaises(ValueError):
            merge(self.stock, self.stock, self.core, [dict(start=0x47BE0000, end=0x47BE0000)])


if __name__ == '__main__':
    unittest.main()
