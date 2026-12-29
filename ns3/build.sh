#!/bin/bash
# Builds ns3/<program>.cc against an existing ns-3 build, outside the ns-3 tree.
#   ns3/build.sh default|opt [program]     -> results/ns3/bin/<program>-<profile>
# default: ~/ns-3/build (asserts on).  opt: ~/ns-3-opt/build, configured with
#   cmake -G Ninja -S ~/ns-3 -B ~/ns-3-opt/cmake -DCMAKE_BUILD_TYPE=release \
#     -DNS3_OUTPUT_DIRECTORY=$HOME/ns-3-opt/build -DNS3_ENABLED_MODULES="lte;applications;point-to-point;internet;mobility" \
#     -DNS3_EXAMPLES=OFF -DNS3_TESTS=OFF -DNS3_ASSERT=OFF -DNS3_LOG=OFF -DNS3_NATIVE_OPTIMIZATIONS=ON
#   ninja -C ~/ns-3-opt/cmake
set -e
cd "$(dirname "${BASH_SOURCE[0]}")/.."
profile=${1:-opt}; prog=${2:-ho-speed}
case $profile in
  default) dir=$HOME/ns-3/build; flags="-O2 -g -DNS3_ASSERT_ENABLE -DNS3_LOG_ENABLE" ;;
  opt) dir=$HOME/ns-3-opt/build; flags="-O3 -march=native" ;;
  *) echo "unknown profile $profile"; exit 2 ;;
esac
mkdir -p results/ns3/bin
libs=$(ls "$dir"/lib/libns3*.so | sed 's|.*/lib|-l|; s|\.so$||')
g++ -std=c++23 $flags -I"$dir/include" "ns3/$prog.cc" -o "results/ns3/bin/$prog-$profile" \
    -L"$dir/lib" -Wl,-rpath,"$dir/lib" $libs
echo "results/ns3/bin/$prog-$profile"
