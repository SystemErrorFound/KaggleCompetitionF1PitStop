import kagglehub

path = kagglehub.competition_download(
	'playground-series-s6e5',
	output_dir='data',
	force_download=True,
)

print("Path to competition files:", path)