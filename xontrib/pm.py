"""Persistent aliases for package managers."""

from os import pathsep as _pathsep
from shutil import which as _which

from xonsh.built_ins import XSH as _XSH

_pm = {
    'apt': {    
        'install': 'sudo apt install',
        'instally': 'sudo apt install -y',
        'uninstall': 'sudo apt uninstall',
        'search': 'sudo apt search',
    },    
    'brew': {
        'install': 'brew install',
        'uninstall': 'brew uninstall',
        'search': 'brew search',
    },
    'conda': {
        'install': 'conda install',
        'uninstall': 'conda uninstall',        
    },
    'mamba': {
        'install': 'conda install',
        'uninstall': 'conda uninstall',        
    },
    'xpip': {
        'install': 'xpip install',
        'instally': 'xpip install -y',
        'instally-force': 'xpip install -y --force-reinstall',
        'uninstall': 'xpip uninstall',
    },    
    'pip': {
        'install': 'pip install',
        'instally': 'pip install -y',
        'instally-force': 'pip install -y --force-reinstall',
        'uninstall': 'pip uninstall',
    },
    'pacman': { # Aliases from https://devhints.io/pacman
        'install': 'sudo pacman -Sy',
        'uninstall': 'sudo pacman -Rsc',
        'search': 'sudo pacman -Ss',
        'upgrade-everything': 'sudo pacman -Syu',
        'package-info': 'sudo pacman -Qii',
        'package-unneeded-list': 'sudo pacman -Qdt',
        'package-unneeded-uninstall': 'sudo pacman -Rns @($(pacman -Qdtq).splitlines())',
    },
    'pkg': { # FreeBSD
        'install': 'sudo pkg install',
        'instally': 'sudo pkg install -y',
        'uninstall': 'sudo pkg uninstall',
    },        
    'port': {  # https://www.macports.org/
        'install': 'port install',
        'uninstall': 'port uninstall',
        'installed': 'port installed',
    },
    'yum': {    
        'install': 'sudo yum install',
        'instally': 'sudo yum install -y',
        'uninstall': 'sudo yum uninstall',
        'search': 'sudo yum search',
    },
    'zap': { # https://github.com/srevinsaju/zap
        'install': 'sudo zap install',
        'search': 'sudo zap search',
    },
    'guix': {
        'install': 'guix install',
        'uninstall': 'guix remove',
        'search': 'guix search',
        'upgrade-everything': 'guix upgrade',
        'package-info': 'guix show',
    },
}


def _find_managers():
    # Xonsh's PATH can change independently of os.environ, e.g. in a venv.
    path = _pathsep.join(_XSH.env['PATH'])
    for name in _pm:
        executable = _which(name, path=path)
        if executable:
            yield name, executable


def _show_pm(args, stdin, stdout):
    managers = list(_find_managers())
    width = max((len(name) for name, _ in managers), default=0)
    for name, executable in managers:
        print(f'{name:<{width}}  {executable}', file=stdout)


for _name, _ in _find_managers():
    aliases |= {_name + '-' + alias: value for alias, value in _pm[_name].items()}

aliases['pm'] = _show_pm
