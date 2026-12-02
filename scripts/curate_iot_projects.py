"""Replace the six imported IoT placeholders with reviewed, individual examples."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / 'deep-library.json'
rows = json.loads(path.read_text())

# The sample projects are illustrations, not screenshots or promises about output.
content = {
    'BirdNET-Go': (
        'Self-hosted AI listens to a microphone and identifies birds, bats, and other wildlife. It shows sound recordings, spectrograms, and species detections in a web dashboard.',
        'Watch a backyard microphone detect a cactus wren and show its call on a spectrogram.',
        '1. Open the BirdNET-Go installation guide and check the supported computer and microphone. 2. Install it on a Raspberry Pi, mini PC, or home server using the project instructions. 3. Point it at a microphone, listen to one recorded detection, and compare the suggested species with the sound and location.',
        'Wildlife sound monitor', 'birdnet-go.webp'),
    'Coffee Edition': (
        'A DIY setup that turns your own notes into a printed morning newspaper. A Claude routine writes a draft, GitHub Actions prepares the pages, and a Raspberry Pi Pico W sends them to a compatible network printer.',
        'Print a personal two-page morning paper about your garden notes and local weather.',
        '1. Read the project README and its hardware requirements: a Pico W, compatible network printer, GitHub account, and Claude Code routines. 2. Create a private copy and add one note. 3. Follow its setup prompt and print the included test page before enabling the nightly routine.',
        'AI-written paper', 'coffee-edition.webp'),
    'Electrum': (
        'An AI-assisted planning kit for a hardware product with software inside. It walks through requirements, decisions, specifications, and materials a team can review.',
        'Plan a sensor-controlled soap-bubble machine and inspect its component and software requirements.',
        '1. Open the Electrum README and look at its automated bubble-maker walkthrough. 2. Choose a small device idea and follow one of the supported setup routes. 3. Describe the product in one sentence, then check the generated requirements and engineering choices with a qualified builder.',
        'Hardware product planning', 'electrum.webp'),
    'ForestHub': (
        'An edge AI platform for running models and agents near machines or sensors. A factory could analyze measurements locally and flag changes that may need maintenance.',
        'See an industrial motor sensor trend flag an unusual vibration for a maintenance review.',
        '1. Open ForestHub and read its edge AI examples and supported hardware. 2. Choose one sensor signal, such as vibration, and configure a small test on supported equipment. 3. Review any anomaly with a real measurement before changing a machine setting.',
        'Industrial edge AI', 'foresthub.webp'),
    'IoT DC3': (
        'An open-source industrial device platform with drivers, dashboards, and an AI agent connection. It can collect equipment measurements and let authorized assistants ask about them.',
        'View a building ventilation dashboard and ask which unit showed a temperature spike.',
        '1. Open the repository and read its AI overview and setup requirements. 2. Start with its simulated driver instead of live equipment. 3. Connect a sample device, view its measurements, and test a read-only question before granting control permissions.',
        'AI for connected equipment', 'iot-dc3.webp'),
    'Tapo': (
        'An unofficial code library and MCP server for compatible TP-Link Tapo smart devices. A configured AI assistant can read or control supported lights, plugs, and other devices.',
        'Ask an assistant to turn on a living-room lamp and confirm the smart plug state.',
        '1. Check the supported-device list and the Tapo MCP setup guide. 2. Pair a supported lamp or plug in Tapo first. 3. Configure the MCP server in a compatible assistant, test a harmless status request, and approve control only for devices you intend to use.',
        'Smart home AI connection', 'tapo.webp'),
}

found = set()
for row in rows:
    if row.get('c') != 'IoT':
        continue
    name = row['n']
    if name not in content:
        raise ValueError(f'Unreviewed IoT entry: {name}')
    description, example, steps, subcategory, image = content[name]
    row.update(d=description, e=example, h=steps, s=subcategory,
               p='A specific illustrated sample project; read the maker\'s page for current requirements.',
               i='assets/iot-projects/' + image)
    found.add(name)

assert found == content.keys(), (found, content.keys())
assert len({row['i'] for row in rows if row.get('c') == 'IoT'}) == 6
path.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
