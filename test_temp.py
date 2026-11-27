from temp import tem
def test_tem():
        assert tem(10) == "cold"
def test_tem_warm():
        assert tem(20) == "warm"    
def test_tem_hot():
        assert tem(35) == "hot"