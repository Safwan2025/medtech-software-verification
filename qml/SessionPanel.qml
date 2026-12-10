import QtQuick
Item {
    id: panel
    property string stateName: "Idle"
    property int frameCount: 0
    function start() { if (stateName === "Idle") stateName = "Live" }
    function freeze() { if (stateName === "Live") stateName = "Frozen" }
    function resume() { if (stateName === "Frozen") stateName = "Live" }
    function ingest() { if (stateName === "Live") frameCount++ }
    function fault() { stateName = "Fault" }
    function resetFault() { if (stateName === "Fault") { stateName = "Idle"; frameCount = 0 } }
}
