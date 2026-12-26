# the moving box against its exact answers: three meshes, then half the time step
export FLOW_LIB=$PWD/flow/lib/libengineMotion.so
( FLOW_NP=1 python flow/slide_test.py closed 4 2 2 .5 1000 _co5; FLOW_NP=1 python flow/slide_test.py open 4 2 2 .5 1000 _co5; FLOW_NP=1 python flow/slide_test.py open 4 2 2 .25 2000 _co25 ) & 
( FLOW_NP=3 python flow/slide_test.py closed 8 2 2 .5 1000 _co5; FLOW_NP=3 python flow/slide_test.py open 8 2 2 .5 1000 _co5 ) &
( FLOW_NP=8 python flow/slide_test.py closed 12 2 2 .5 1000 _co5; FLOW_NP=8 python flow/slide_test.py open 12 2 2 .5 1000 _co5 ) & wait
