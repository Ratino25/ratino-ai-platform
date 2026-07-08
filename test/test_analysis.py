from plugins.finance.analysis import AnalysisService


def main():

    analysis = AnalysisService()

    result = analysis.analyze("BBCA")

    print(result)


if __name__ == "__main__":
    main()