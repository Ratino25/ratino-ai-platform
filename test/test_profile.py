from plugins.finance.service import FinanceService


def main():

    service = FinanceService()

    print(service.get_profile("BBCA").model_dump())


if __name__ == "__main__":
    main()