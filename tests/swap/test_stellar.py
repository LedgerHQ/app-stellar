from decimal import Decimal

import pytest
from application_client.stellar_command_sender import Errors, StellarCommandSender
from application_client.stellar_currency_utils import XLM_PATH
from ledger_app_clients.exchange.test_runner import (
    ALL_TESTS_EXCEPT_THORSWAP,
    ExchangeTestRunner,
)
from stellar_sdk import Account, Asset, Keypair, Network, TransactionBuilder
from stellar_sdk.utils import sha256

from . import cal_helper as cal

# Address of the Speculos default seed on XLM_PATH
XLM_SOURCE_ACCOUNT = "GCNCEJIAZ5D3APIF5XWAJ3JSSTHM4HPHE7GK3NAB6R6WWSZDB2A2BQ5B"
# Stroops per XLM
XLM_DECIMALS = 7


def craft_payment_tx(destination: str, send_amount: int, fees: int, memo: str) -> bytes:
    """Build the signature payload of a single XLM payment, as expected by the app in swap mode."""
    # The builder increments the sequence number of the source account
    source = Account(XLM_SOURCE_ACCOUNT, sequence=0x0123456789ABCDEF - 1)
    envelope = (
        TransactionBuilder(
            source_account=source,
            network_passphrase=Network.PUBLIC_NETWORK_PASSPHRASE,
            base_fee=fees,
        )
        .add_text_memo(memo)
        .append_payment_op(
            destination=destination,
            asset=Asset.native(),
            amount=Decimal(send_amount).scaleb(-XLM_DECIMALS),
        )
        .build()
    )
    return envelope.signature_base()


# ExchangeTestRunner implementation for Stellar.
# StellarTests extends ExchangeTestRunner and in doing so inherits all necessary boilerplate and
# test management features.
# We only need to set the values we want to use for our test and the final payment request
class StellarTests(ExchangeTestRunner):
    # The coin configuration of our currency
    currency_configuration = cal.XLM_CURRENCY_CONFIGURATION
    # A valid template address of a supposed trade partner.
    valid_destination_1 = "GCKUD4BHIYSAYHU7HBB5FDSW6CSYH3GSOUBPWD2KE7KNBERP4BSKEJDV"
    # A memo to use associated with the destination address if applicable.
    valid_destination_memo_1 = ""
    # A second valid template address of a supposed trade partner.
    valid_destination_2 = "GB5ZQJYKSZP3JOMOCWCBI7SPQUBW6ZL3642FUB7IYNAOC2EQMAFXI3P2"
    # A second memo to use associated with the destination address if applicable.
    valid_destination_memo_2 = "starlight"
    # The address of the Speculos seed on the XLM_PATH.
    valid_refund = XLM_SOURCE_ACCOUNT
    valid_refund_memo = ""

    # Values we ask the ExchangeTestRunner to use in the test setup (in stroops)
    valid_send_amount_1 = 10000000
    valid_send_amount_2 = 446739662
    valid_fees_1 = 100
    valid_fees_2 = 10078

    # Fake addresses to test the address rejection code.
    fake_refund = "abcdabcd"
    fake_refund_memo = ""
    fake_payout = "abcdabcd"
    fake_payout_memo = ""

    # The error code we expect our application to respond when encountering errors.
    signature_refusal_error_code = Errors.SW_SWAP_CHECK_FAIL

    # The final transaction to craft and send as part of the SWAP finalization.
    # This function will be called by the ExchangeTestRunner in a callback like way
    def perform_final_tx(self, destination, send_amount, fees, memo):
        tx = craft_payment_tx(destination=destination, send_amount=send_amount, fees=fees, memo=memo)

        # Send the TX
        rapdu = StellarCommandSender(self.backend).sign_tx_sync(path=XLM_PATH, transaction=tx)

        # Check the signature: raises BadSignatureError if the app signed anything else
        Keypair.from_public_key(XLM_SOURCE_ACCOUNT).verify(sha256(tx), rapdu.data)


# We use a class to reuse the same Speculos instance (faster performances)
class TestsStellar:
    # Run all the tests applicable to our setup: here we don't test Thorswap / LiFi
    @pytest.mark.parametrize("test_to_run", ALL_TESTS_EXCEPT_THORSWAP)
    def test_stellar(self, backend, exchange_navigation_helper, test_to_run):
        # Call run_test method of ExchangeTestRunner
        StellarTests(backend, exchange_navigation_helper).run_test(test_to_run)
