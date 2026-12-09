"""Register testbench-owned fixtures here; keep one suite pytest root."""

pytest_plugins = (
    "ucv.pytest_selftest",
    "suites.cache.l2.testbenches.bus_error_unit.tests.fixtures",
    "suites.cache.l2.testbenches.sink_c.tests.fixtures",
    "suites.cache.l2.testbenches.txdat.tests.fixtures",
    "suites.cache.l2.testbenches.arbiter.tests.fixtures",
    "suites.cache.l2.testbenches.mmio_bridge_entry.tests.fixtures",
    "suites.cache.l2.testbenches.queue.tests.fixtures",
)
