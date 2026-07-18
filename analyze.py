from plugins.finance.analysis import AnalysisService
import json
import sys

symbol = sys.argv[1]

service = AnalysisService()

result = service.analyze(symbol)

print(json.dumps(result.__dict__, indent=2, ensure_ascii=False))
