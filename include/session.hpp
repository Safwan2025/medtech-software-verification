#pragma once
#include <cstdint>
enum class State { Idle, Live, Frozen, Fault };
class Session {
    State state_=State::Idle;
    std::uint64_t frames_=0;
public:
    State state() const{return state_;}
    std::uint64_t frames() const{return frames_;}
    bool start(){if(state_!=State::Idle)return false;state_=State::Live;return true;}
    bool freeze(){if(state_!=State::Live)return false;state_=State::Frozen;return true;}
    bool resume(){if(state_!=State::Frozen)return false;state_=State::Live;return true;}
    bool ingest(){if(state_!=State::Live)return false;++frames_;return true;}
    void fault(){state_=State::Fault;}
    bool reset(){if(state_!=State::Fault)return false;state_=State::Idle;frames_=0;return true;}
};
