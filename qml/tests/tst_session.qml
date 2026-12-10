import QtQuick
import QtTest
import ".." as App
TestCase {
    name: "SessionPanel"
    App.SessionPanel { id: panel }
    function init() { panel.fault(); panel.resetFault() }
    function test_frozenStopsFrames() {
        panel.start(); panel.ingest(); panel.freeze(); panel.ingest()
        compare(panel.frameCount, 1)
        panel.resume(); panel.ingest(); compare(panel.frameCount, 2)
    }
    function test_faultRequiresReset() {
        panel.start(); panel.fault(); panel.resume(); panel.start()
        compare(panel.stateName, "Fault")
        panel.resetFault(); compare(panel.stateName, "Idle")
    }
}
