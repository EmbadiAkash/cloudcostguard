"""Optional hook for Adaption Labs (the challenge sponsor).

NOTE: I have not wired a real API call here because the Adaption API details
must be taken from their official docs (linked in the challenge hub).
Replace `adapt_dataset` with a call to their SDK/REST API using the
credits from your free Adaption account. Keep the API key in an
environment variable (.env), NEVER in the repo.
"""
import os
import pandas as pd


def adapt_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Placeholder: returns the data unchanged if no key is configured."""
    api_key = os.getenv("ADAPTION_API_KEY")
    if not api_key:
        return df  # offline mode, project still works
    # TODO: call the Adaption platform here, e.g. to enrich/augment the
    # synthetic billing data, then return the adapted DataFrame.
    return df
