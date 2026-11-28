from parking import fee
def test_two():assert fee("two",2)==100
def test_four():assert fee("four",3)==200
def test_heavy():assert fee("heavy",1)==200
