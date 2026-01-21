from pybeamline.filters import retains_on_event_attribute_equal_filter
from pybeamline.sinks.print_sink import print_sink
from pybeamline_real_sources.wikimedia import wikimedia_source

wikimedia_source().pipe(
	retains_on_event_attribute_equal_filter("wiki", ["dewiki"])
).subscribe(print_sink())
