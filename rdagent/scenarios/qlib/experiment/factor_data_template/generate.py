import qlib
from qlib.data import D

# 지수(KOSPI, KOSDAQ, KS200)는 종목이 아니라서 뺀다
INDEXES = {"KOSPI", "KOSDAQ", "KS200"}
FIELDS = ["$open", "$close", "$high", "$low", "$volume", "$factor"]


def main():
    qlib.init(provider_uri="~/.qlib/qlib_data/kr_data")

    instruments = [i for i in D.list_instruments(D.instruments("all"), as_list=True) if i not in INDEXES]

    data = D.features(instruments, FIELDS, freq="day").swaplevel().sort_index()
    data.to_hdf("./daily_pv_all.h5", key="data")

    data = (
        (
            D.features(instruments, FIELDS, start_time="2022-01-01", end_time="2023-12-31", freq="day")
            .swaplevel()
            .sort_index()
        )
        .swaplevel()
        .pipe(lambda df: df.loc[df.index.get_level_values("instrument").unique()[:100]])
        .swaplevel()
        .sort_index()
    )
    data.to_hdf("./daily_pv_debug.h5", key="data")


# 맥은 멀티프로세싱을 spawn 방식으로 해서, 이 보호 장치가 있어야 한다
if __name__ == "__main__":
    main()
