import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import chandas


def metres(name):
    return [chandas.verse(v) for v in chandas.verses((ROOT / 'stotras' / f'{name}.tex').read_text(encoding='utf-8')) if v]


def test_known_metres():
    assert set(metres('big/SaundaryaLahari')) == {'शिखरिणी'}
    assert set(metres('subrahmanya/SubrahmanyaBhujangam')) == {'भुजङ्गप्रयातम्'}
    assert set(metres('lakshmi/KanakadharaStavam')) >= {'वसन्ततिलका'}


def test_sixteen_syllables_are_not_always_anushtubh():
    assert chandas.verse(['मुदाकरात्तमोदकं सदा विमुक्तिसाधकं', 'कलाधरावतंसकं विलासिलोकरक्षकम्']) == 'पञ्चचामरम्'


def test_gajendra_and_kunti_scan():
    assert None not in metres('krishna/KuntiStuti')
    assert metres('krishna/GajendraMoksha').count(None) == 1    # 8-3-2 begins with an ॐ outside the metre
