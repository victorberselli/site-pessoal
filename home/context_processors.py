from .assets import asset_version


def assets(request):
    return {'asset_version': asset_version()}
