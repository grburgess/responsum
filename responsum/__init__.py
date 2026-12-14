from importlib.metadata import version

from responsum.response import OGIPResponse, InstrumentResponse

__all__ = ['OGIPResponse', 'InstrumentResponse']

__version__ = version("responsum")
