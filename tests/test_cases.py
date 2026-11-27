import unittest
import numpy as np
from gorev1.clean_gnss import clean
from gorev2.color_demo import detect, lock_condition, LockTimer, annotate, load_font


class GnssTests(unittest.TestCase):
    def test_gap_uses_elapsed_time(self):
        xy = np.array([[0,0], [7.5,0], [np.nan,np.nan], [np.nan,np.nan], [np.nan,np.nan], [37.5,0]])
        fixed, state = clean(np.arange(6)*.5, xy)
        self.assertEqual(state[-1], 'accepted')
        np.testing.assert_allclose(fixed[:,0], np.arange(6)*7.5)

    def test_jump_does_not_poison_next_point(self):
        fixed, state = clean([0,.5,1,1.5], [[0,0],[100,100],[15,0],[22.5,0]])
        self.assertEqual(state.tolist(), ['accepted','jump','accepted','accepted'])
        np.testing.assert_allclose(fixed[1], [7.5,0])

    def test_edges_not_extrapolated(self):
        fixed, _ = clean([0,1,2,3], [[np.nan,0],[0,0],[10,0],[np.nan,np.nan]])
        self.assertTrue(np.isnan(fixed[[0,3]]).all())

    def test_bad_time_or_too_few_anchors(self):
        for t, xy in [([0,0], [[0,0],[1,0]]), ([0,1], [[0,0],[np.nan,np.nan]])]:
            with self.assertRaises(ValueError):
                clean(t, xy)


class ColorTests(unittest.TestCase):
    def test_center_and_or_condition_and_edges(self):
        self.assertTrue(lock_condition((490,390,20,60),1000,1000))
        self.assertTrue(lock_condition((220,470,60,60),1000,1000))  # merkez tam sol sınır
        self.assertFalse(lock_condition((219,470,60,60),1000,1000))
        self.assertFalse(lock_condition((480,480,40,40),1000,1000))
        self.assertFalse(lock_condition(None,1000,1000))

    def test_timer_is_continuous_and_resets(self):
        timer = LockTimer()
        self.assertEqual(timer.update(True,10),0)
        self.assertEqual(timer.update(True,12.5),2.5)
        self.assertEqual(timer.update(False,13),0)
        self.assertEqual(timer.update(True,14),0)

    def test_detection_and_exact_red_box(self):
        frame = np.zeros((540,960,3), np.uint8)
        frame[200:280,400:480] = (0,255,0)
        box, _ = detect(frame)
        self.assertEqual(box, (400,200,80,80))
        out = annotate(frame, box, True, 1.0, load_font(), '12:34:56.789')
        self.assertEqual(out[200,400].tolist(), [0,0,255])
        self.assertIsNone(detect(np.zeros_like(frame))[0])


if __name__ == '__main__':
    unittest.main()
