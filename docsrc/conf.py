from pathlib import Path
from photon_platform.publish.global_conf import *  # noqa: F403

version = ""

org = "phi-WORKS"
org_name = "phi-WORKS"

repo = "phi-WORKS.github.io"
repo_name = "phi-WORKS"

setup_globals(org, org_name, repo, repo_name)
register_sisters("orders", org="phi-WORKS")

card_sites = {
    "orders": "https://phi-works.github.io/orders",
}

card_site_meta = {
    "orders": {
        "kinds": ["Orders", "Fabrication"],
        "topics": ["Joinery", "Standards", "Kinematics", "Habitat", "Orders"],
        "github_url": "https://github.com/phi-WORKS/orders",
        "project_description": (
            "Classic fabrication, joinery (Moxon, Roubo, Nicholson, Kigumi), "
            "dimensional standards (Renard ISO 3, ISO metric threads & fits, NIST PS 20 lumber), "
            "Reuleaux kinematics, Yeomans Scale of Permanence, and Permaculture Zones 0-5."
        ),
    },
}

if "autoapi.extension" in extensions:
    extensions.remove("autoapi.extension")

# Keep only local inventories present on disk for warning-free offline builds
for _key in list(intersphinx_mapping.keys()):
    _entry = intersphinx_mapping[_key]
    _target = _entry[1] if isinstance(_entry, tuple) and len(_entry) >= 2 else None
    _local = _target[0] if isinstance(_target, tuple) and _target else _target
    if not (isinstance(_local, str) and Path(_local).is_file()):
        intersphinx_mapping.pop(_key, None)

html_theme = "foundation"
site_title = "phi-WORKS"
project = site_title
html_title = site_title
blog_title = site_title
html_logo = "_static/phi-works.svg"
html_favicon = "_static/logo.png"

html_baseurl = "https://phi-works.github.io/"
html_base_url = "https://phi-works.github.io/"
blog_baseurl = "https://phi-works.github.io/"
