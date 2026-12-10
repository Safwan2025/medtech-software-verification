#include "session.hpp"
#include <QtTest>
class StateTests:public QObject {
    Q_OBJECT
private slots:
    void R01_start(){Session s;QVERIFY(s.state()==State::Idle);QVERIFY(s.start());QVERIFY(!s.start());}
    void R02_freeze(){Session s;QVERIFY(s.start());QVERIFY(s.ingest());QVERIFY(s.freeze());QVERIFY(!s.ingest());QCOMPARE(s.frames(),std::uint64_t(1));QVERIFY(s.resume());QVERIFY(s.ingest());}
    void R03_fault(){Session s;s.start();s.fault();QVERIFY(!s.start());QVERIFY(!s.ingest());QVERIFY(!s.resume());QVERIFY(s.reset());QVERIFY(s.state()==State::Idle);QCOMPARE(s.frames(),std::uint64_t(0));}
    void R04_invalidTransitions(){Session s;QVERIFY(!s.freeze());QVERIFY(!s.resume());QVERIFY(!s.reset());QVERIFY(!s.ingest());}
};
QTEST_APPLESS_MAIN(StateTests)
#include "state_tests.moc"
