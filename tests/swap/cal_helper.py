from application_client.stellar_currency_utils import XLM_PATH
from ledger_app_clients.exchange.cal_helper import CurrencyConfiguration
from ragger.bip import pack_derivation_path
from ragger.utils import create_currency_config

# Define a configuration for each currency used in our tests

# XLM currency definition
XLM_CONF = create_currency_config("XLM", "Stellar", sub_coin_config=None)
# Serialized derivation path for the Stellar app
XLM_PACKED_DERIVATION_PATH = pack_derivation_path(XLM_PATH)
# Coin configuration mock as stored in CAL for the SWAP feature
XLM_CURRENCY_CONFIGURATION = CurrencyConfiguration(
    ticker="XLM", conf=XLM_CONF, packed_derivation_path=XLM_PACKED_DERIVATION_PATH
)
