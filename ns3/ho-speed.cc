// 7-cell (or 2-cell) LTE handover scenario for ns-3.49: how fast does it run?
// Decision D14, docs/arastirma/2026-12-24_karar_d14_ve_ns3_hiz_testi.md.
// One UE on a random polyline inside a 500 m circle (decision D1), A3 handover
// with the setting from the command line, radio link failure per decision D11.
// Build with ns3/build.sh; prints one JSON line per run.
#include "ns3/applications-module.h"
#include "ns3/core-module.h"
#include "ns3/internet-module.h"
#include "ns3/lte-module.h"
#include "ns3/mobility-module.h"
#include "ns3/point-to-point-module.h"

#include <chrono>
#include <cmath>
#include <iostream>
#include <random>

using namespace ns3;

static uint32_t g_hoStart = 0, g_hoOk = 0, g_hoFail = 0, g_rlf = 0, g_conn = 0, g_reports = 0;

static void HoStart(uint64_t, uint16_t, uint16_t, uint16_t) { ++g_hoStart; }
static void HoOk(uint64_t, uint16_t, uint16_t) { ++g_hoOk; }
static void HoFail(uint64_t, uint16_t, uint16_t) { ++g_hoFail; }
static void Rlf(uint64_t, uint16_t, uint16_t) { ++g_rlf; }
static void Conn(uint64_t, uint16_t, uint16_t) { ++g_conn; }
static void Report(uint64_t, uint16_t, uint16_t, LteRrcSap::MeasurementReport) { ++g_reports; }

int
main(int argc, char* argv[])
{
    uint32_t cells = 7, prb = 50, seed = 1, tttMs = 320;
    double simTime = 180, speed = 11, a3Db = 3;
    bool realRrc = true, traffic = false;
    std::string fading; // path of a .fad trace; empty = no fast fading
    CommandLine cmd(__FILE__);
    cmd.AddValue("cells", "Number of cells (first is the centre)", cells);
    cmd.AddValue("prb", "Bandwidth in resource blocks", prb);
    cmd.AddValue("simTime", "Simulated seconds", simTime);
    cmd.AddValue("speed", "UE speed in m/s", speed);
    cmd.AddValue("a3", "A3 margin in dB (ns-3 calls it Hysteresis)", a3Db);
    cmd.AddValue("ttt", "Time to trigger in ms", tttMs);
    cmd.AddValue("realRrc", "Real (over the air) instead of ideal RRC", realRrc);
    cmd.AddValue("fading", "Fast-fading trace file", fading);
    cmd.AddValue("traffic", "UDP down- and uplink, one packet per 10 ms", traffic);
    cmd.AddValue("seed", "Route and random stream seed", seed);
    cmd.Parse(argc, argv);
    const auto w0 = std::chrono::steady_clock::now();

    RngSeedManager::SetSeed(1000 + seed);
    Config::SetDefault("ns3::LteHelper::UseIdealRrc", BooleanValue(!realRrc));
    Config::SetDefault("ns3::LteEnbPhy::TxPower", DoubleValue(46.0));
    Config::SetDefault("ns3::LteUePhy::Qout", DoubleValue(-8.0));
    Config::SetDefault("ns3::LteUePhy::Qin", DoubleValue(-6.0));
    Config::SetDefault("ns3::LteUeRrc::T310", TimeValue(MilliSeconds(1000)));
    Config::SetDefault("ns3::LteUeRrc::N310", UintegerValue(1));
    Config::SetDefault("ns3::LteUeRrc::N311", UintegerValue(1));

    Ptr<LteHelper> lte = CreateObject<LteHelper>();
    Ptr<PointToPointEpcHelper> epc = CreateObject<PointToPointEpcHelper>();
    lte->SetEpcHelper(epc);
    lte->SetSchedulerType("ns3::RrFfMacScheduler");
    lte->SetHandoverAlgorithmType("ns3::A3RsrpHandoverAlgorithm");
    lte->SetHandoverAlgorithmAttribute("Hysteresis", DoubleValue(a3Db));
    lte->SetHandoverAlgorithmAttribute("TimeToTrigger", TimeValue(MilliSeconds(tttMs)));
    lte->SetEnbDeviceAttribute("DlBandwidth", UintegerValue(prb));
    lte->SetEnbDeviceAttribute("UlBandwidth", UintegerValue(prb));
    lte->SetEnbDeviceAttribute("DlEarfcn", UintegerValue(2850));
    lte->SetEnbDeviceAttribute("UlEarfcn", UintegerValue(20850));
    lte->SetUeDeviceAttribute("DlEarfcn", UintegerValue(2850));
    // TR 36.814 UMa: 128.1 + 37.6 log10(d_km) = 15.3 dB at 1 m, exponent 3.76
    lte->SetAttribute("PathlossModel", StringValue("ns3::LogDistancePropagationLossModel"));
    lte->SetPathlossModelAttribute("Exponent", DoubleValue(3.76));
    lte->SetPathlossModelAttribute("ReferenceLoss", DoubleValue(15.3));
    if (!fading.empty())
    {
        lte->SetFadingModel("ns3::TraceFadingLossModel");
        lte->SetFadingModelAttribute("TraceFilename", StringValue(fading));
        lte->SetFadingModelAttribute("TraceLength", TimeValue(Seconds(10)));
        lte->SetFadingModelAttribute("SamplesNum", UintegerValue(10000));
        lte->SetFadingModelAttribute("WindowSize", TimeValue(Seconds(0.5)));
        lte->SetFadingModelAttribute("RbNum", UintegerValue(100));
    }

    NodeContainer enbs, ues;
    enbs.Create(cells);
    ues.Create(1);
    Ptr<ListPositionAllocator> sites = CreateObject<ListPositionAllocator>();
    sites->Add(Vector(0, 0, 25));
    for (uint32_t i = 1; i < cells; ++i)
    {
        const double a = (i - 1) * M_PI / 3;
        sites->Add(Vector(500 * std::cos(a), 500 * std::sin(a), 25));
    }
    MobilityHelper mob;
    mob.SetPositionAllocator(sites);
    mob.SetMobilityModel("ns3::ConstantPositionMobilityModel");
    mob.Install(enbs);

    MobilityHelper ueMob;
    ueMob.SetMobilityModel("ns3::WaypointMobilityModel");
    ueMob.Install(ues);
    Ptr<WaypointMobilityModel> way = ues.Get(0)->GetObject<WaypointMobilityModel>();
    std::mt19937 rng(seed);
    std::uniform_real_distribution<double> ang(0, 2 * M_PI), len(100, 400);
    double t = 0, x = 50, y = 30;
    way->AddWaypoint(Waypoint(Seconds(0), Vector(x, y, 1.5)));
    while (t <= simTime)
    {
        const double l = len(rng), a = ang(rng);
        const double nx = x + l * std::cos(a), ny = y + l * std::sin(a);
        if (std::hypot(nx, ny) > 500)
        {
            continue; // redraw: stay inside the 500 m circle
        }
        t += l / speed;
        x = nx;
        y = ny;
        way->AddWaypoint(Waypoint(Seconds(t), Vector(x, y, 1.5)));
    }

    NetDeviceContainer enbDevs = lte->InstallEnbDevice(enbs);
    NetDeviceContainer ueDevs = lte->InstallUeDevice(ues);
    lte->AssignStreams(enbDevs, 100);
    lte->AssignStreams(ueDevs, 5000);
    InternetStackHelper inet;
    inet.Install(ues);
    Ipv4InterfaceContainer ueIp = epc->AssignUeIpv4Address(ueDevs);
    lte->AttachToClosestEnb(ueDevs, enbDevs);
    lte->AddX2Interface(enbs);

    if (traffic)
    {
        NodeContainer host;
        host.Create(1);
        inet.Install(host);
        PointToPointHelper p2p;
        p2p.SetDeviceAttribute("DataRate", StringValue("100Gb/s"));
        p2p.SetChannelAttribute("Delay", TimeValue(MilliSeconds(10)));
        Ipv4AddressHelper ip;
        ip.SetBase("1.0.0.0", "255.0.0.0");
        Ipv4InterfaceContainer hostIp = ip.Assign(p2p.Install(epc->GetPgwNode(), host.Get(0)));
        Ipv4StaticRoutingHelper routing;
        routing.GetStaticRouting(host.Get(0)->GetObject<Ipv4>())
            ->AddNetworkRouteTo(Ipv4Address("7.0.0.0"), Ipv4Mask("255.0.0.0"), 1);
        routing.GetStaticRouting(ues.Get(0)->GetObject<Ipv4>())
            ->SetDefaultRoute(epc->GetUeDefaultGatewayAddress(), 1);
        UdpClientHelper dl(ueIp.GetAddress(0), 10001), ul(hostIp.GetAddress(1), 20001);
        for (auto* c : {&dl, &ul})
        {
            c->SetAttribute("Interval", TimeValue(MilliSeconds(10)));
            c->SetAttribute("MaxPackets", UintegerValue(1000000));
        }
        dl.Install(host.Get(0)).Start(Seconds(0.5));
        ul.Install(ues.Get(0)).Start(Seconds(0.5));
        PacketSinkHelper sinkDl("ns3::UdpSocketFactory", InetSocketAddress(Ipv4Address::GetAny(), 10001));
        PacketSinkHelper sinkUl("ns3::UdpSocketFactory", InetSocketAddress(Ipv4Address::GetAny(), 20001));
        sinkDl.Install(ues.Get(0)).Start(Seconds(0));
        sinkUl.Install(host.Get(0)).Start(Seconds(0));
    }

    const std::string ue = "/NodeList/*/DeviceList/*/LteUeRrc/";
    Config::ConnectWithoutContext(ue + "HandoverStart", MakeCallback(&HoStart));
    Config::ConnectWithoutContext(ue + "HandoverEndOk", MakeCallback(&HoOk));
    Config::ConnectWithoutContext(ue + "HandoverEndError", MakeCallback(&HoFail));
    Config::ConnectWithoutContext(ue + "RadioLinkFailure", MakeCallback(&Rlf));
    Config::ConnectWithoutContext(ue + "ConnectionEstablished", MakeCallback(&Conn));
    Config::ConnectWithoutContext("/NodeList/*/DeviceList/*/LteEnbRrc/RecvMeasurementReport",
                                  MakeCallback(&Report));

    Simulator::Stop(Seconds(simTime));
    const auto w1 = std::chrono::steady_clock::now();
    Simulator::Run();
    const auto w2 = std::chrono::steady_clock::now();
    const double setup = std::chrono::duration<double>(w1 - w0).count();
    const double run = std::chrono::duration<double>(w2 - w1).count();
    std::cout << "{\"cells\":" << cells << ",\"prb\":" << prb << ",\"realRrc\":" << realRrc
              << ",\"fading\":" << !fading.empty() << ",\"traffic\":" << traffic << ",\"a3\":" << a3Db
              << ",\"ttt\":" << tttMs << ",\"seed\":" << seed << ",\"sim_s\":" << simTime
              << ",\"setup_s\":" << setup << ",\"run_s\":" << run << ",\"x_real\":" << simTime / run
              << ",\"events\":" << Simulator::GetEventCount() << ",\"ho\":" << g_hoOk
              << ",\"ho_start\":" << g_hoStart << ",\"ho_fail\":" << g_hoFail << ",\"rlf\":" << g_rlf
              << ",\"conn\":" << g_conn << ",\"reports\":" << g_reports << "}" << std::endl;
    Simulator::Destroy();
    return 0;
}
