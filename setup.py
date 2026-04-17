#!/usr/bin/env python3
import os

from setuptools import setup

BASEDIR = os.path.abspath(os.path.dirname(__file__))

def required(requirements_file):
    """Read requirements file and remove comments and empty lines."""
    with open(os.path.join(BASEDIR, requirements_file), "r") as f:
        requirements = f.read().splitlines()
        if "MYCROFT_LOOSE_REQUIREMENTS" in os.environ:
            print("USING LOOSE REQUIREMENTS!")
            requirements = [r.replace("==", ">=\").replace("~=", ">=\") for r in requirements]
        return [pkg for pkg in requirements if pkg.strip() and not pkg.startswith("#")]


with open(os.path.join(BASEDIR, "README.md"), "r") as f:
    long_description = f.read()

def get_version():
    """Find the version of the package."""
    version_file = os.path.join(BASEDIR, "ovos_jarvis_plugin", "version.py")
    major, minor, build, alpha = (None, None, None, None)
    with open(version_file) as f:
        for line in f:
            if "VERSION_MAJOR" in line:
                major = line.split("=")[1].strip()
            elif "VERSION_MINOR" in line:
                minor = line.split("=")[1].strip()
            elif "VERSION_BUILD" in line:
                build = line.split("=")[1].strip()
            elif "VERSION_ALPHA" in line:
                alpha = line.split("=")[1].strip()

            if ((major and minor and build and alpha) or "# END_VERSION_BLOCK" in line):
                break

    version = f"{major}.{minor}.{build}"
    if alpha and int(alpha) > 0:
        version += f"a{alpha}"
    return version


PERSONA_ENTRY_POINT = "Jarvis=ovos_jarvis_plugin:JARVIS_PERSONA"
PLUGIN_ENTRY_POINT = "ovos-solver-jarvis-plugin=ovos_jarvis_plugin:JarvisWebhookSolver"


setup(
    name="ovos_jarvis_plugin",
    version=get_version(),
    description="OVOS persona solver plugin that forwards utterances to a Jarvis n8n webhook",
    url="https://github.com/MenneBos/ovos-jarvis-plugin",
    author="MenneBos",
    license="MIT",
    packages=["ovos_jarvis_plugin"],
    zip_safe=True,
    keywords="ovos plugin persona solver webhook jarvis",
    entry_points={
        "opm.plugin.persona": [PERSONA_ENTRY_POINT],
        "opm.solver.question": [PLUGIN_ENTRY_POINT],   # modern correct entry point
        "neon.plugin.solver": [PLUGIN_ENTRY_POINT],    # backward compat alias (deprecated but still works)
    },
    install_requires=required("requirements.txt"),
    long_description=long_description,
    long_description_content_type="text/markdown",
)