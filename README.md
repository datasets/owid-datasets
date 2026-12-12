<a className="gh-badge" href="https://datahub.io/core/owid-datasets"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

# OWID Dataset Collection

**This collection no longer updates.** Our World in Data has archived the upstream repository ([owid/owid-datasets](https://github.com/owid/owid-datasets), last updated April 2025); for current figures use [ourworldindata.org](https://ourworldindata.org/), where every chart offers its data as CSV. Each dataset is a folder under `data/` with its CSV and source notes. `data/index.csv` lists all 914 with their source, years and a link to the CSV; `datapackage-all.json` describes every CSV as a resource, for code that wants them all (the main `datapackage.json` lists only the catalogue, because DataHub's page cannot render 914 files).

This is a collection of datasets with source information in CSV+datapackage format, exported automatically from the ourworldindata.org database. Most datasets included here are annual time series data for social and economic indicators by country.

The repository covers mainly smaller datasets which have been individually uploaded and annotated with source information by OWID authors. We also use some larger external data collections on the website like the World Development Indicators, which aren't currently included here.
