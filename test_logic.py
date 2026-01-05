import pandas as pd

import unittest
from app import calculate_confidence

class TestStockScoring(unittest.TestCase):
    def setUp(self):
        # Create a synthetic dataframe ensuring we have enough rows (>50)
        dates = pd.date_range(start='2023-01-01', periods=100)
        self.df = pd.DataFrame({
            'Open': 100.0,
            'High': 110.0,
            'Low': 90.0,
            'Close': 100.0,
            'Volume': 1000000
        }, index=dates)
        
    def test_ideal_breakout_scenario(self):
        """
        Construct a dataframe that should trigger multiple signals.
        """
        df = self.df.copy()
        
        # 1. Setup SMA Trend: Price > 50 SMA (Score +10)
        # 2. Golden Cross: 50 SMA > 200 SMA (Score +10)
        # We need to simulate a trend.
        # Let's just force the values for the last few rows to make calculation easier 
        # since we are testing calculation logic, not the indicator library correctness.
        # HOWEVER, the function calculates indicators inside.
        # So we must engineer the Close prices to yield the indicators we want.
        
        # Trick: calculating indicators requires past data.
        # Let's create a predictable trend.
        
        # Scenario: 
        # - RSI recovering (30-45)
        # - MACD Cross (Bullish)
        # - Price > 50 SMA
        # - High Volume
        
        # This is hard to engineer perfectly with just prices without a lot of math.
        # Instead, let's mock the indicator columns directly if we can?
        # The function `calculate_confidence` calculates them on the fly.
        # To test effectively without complex data engineering, I might need to 
        # modify `calculate_confidence` to accept pre-calculated df or just trust the library 
        # and test basic scenarios I can easily check.
        
        # Let's try to engineer a simple "Price > 50 SMA" case.
        # Make the last price huge.
        df.iloc[-1, df.columns.get_loc('Close')] = 200
        # The previous 99 were 100. 
        # SMA 50 will be roughly 100. 
        # Price 200 > SMA 100. Should get +10 points.
        
        score, signals = calculate_confidence(df)
        print(f"Test 1 Score: {score}, Signals: {signals}")
        
        # We expect at least "Price > 50 SMA".
        self.assertTrue("Price > 50 SMA" in signals)
        self.assertGreaterEqual(score, 10)

    def test_volume_spike(self):
        df = self.df.copy()
        # Avg volume is 1,000,000
        # Set last volume to 2,000,000 (200% > 115%)
        df.iloc[-1, df.columns.get_loc('Volume')] = 2000000
        
        score, signals = calculate_confidence(df)
        print(f"Test 2 Score: {score}, Signals: {signals}")
        
        self.assertTrue("High Volume (>115% Avg)" in signals)
        
if __name__ == '__main__':
    unittest.main()
