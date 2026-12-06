---
title: "[事件] Popa与Kimwolf百万级安卓影视盒及联网相框借免费看百台频道卖点诱装恶意应用沦为住宅代理并穿透家庭内网案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（波及180万–200万+台Android终端与家庭局域网）"
date: "2026-06"
hop: "Hop-102A"
ui_self_check: "消费者购买宣传“一次付费免费看数百个订阅影视台”的白牌Android电视盒（如SuperBox等）或按提示安装配套看片App联网后，设备即被静默注册进商业住宅代理网络，不仅带宽被用于撞库刷单，攻击者还能反向穿透路由器直接攻击家庭局域网内的其他设备。"
---

# [事件] Popa与Kimwolf百万级安卓影视盒及联网相框借免费看百台频道卖点诱装恶意应用沦为住宅代理并穿透家庭内网案

## 0. §四.4 界面诱骗一句话自检
> 消费者购买宣传“一次付费免费看数百个订阅影视台”的白牌Android电视盒（如SuperBox等）或按提示安装配套看片App联网后，设备即被静默注册进商业住宅代理网络，不仅带宽被用于撞库刷单，攻击者还能反向穿透路由器直接攻击家庭局域网内的其他设备。

## 1. 事件摘要与核心载体
KrebsOnSecurity、奇安信XLab与SANS研究所联合披露席卷全球近200万台非认证Android电视盒、平板及联网数码相框的超大规模住宅代理僵尸网络`Popa`（关联`Vo1d`插件与商业住宅代理网络）及`Kimwolf`（C2域名热度一度超越Google登顶Cloudflare全球第一，超96%指令用于代理转发）：黑产以“免订阅费畅享数百个付费流媒体频道”的强利益卖点在主流电商销售预植后门或诱导首次开机手动安装看片APK的白牌盒子；设备接入家庭Wi-Fi后（甚至访客携带受感染移动设备连入Wi-Fi即可触发），NDK编译的恶意模块便利用DoT加密DNS与区块链域名（EtherHiding）建立持久反向代理隧道，更致命的是`Kimwolf`专门绕过代理服务商对`RFC-1918`私有内网地址段的访问限制，允许外部买流量的黑客穿过家庭防火墙直接扫描渗透局域网内部主机。

## 2. 端侧交互行为链（4 阶段）
1. 以“一次购买永久免费看数百个流媒体付费频道”话术诱导用户购买白牌Android影视盒或按开机向导安装配套影视APK → 2. 设备接入家庭宽带后后台静默拉起NDK原生代理守护（结合wolfSSL椭圆曲线验签、DoT加密与EtherHiding区块链C2抗封禁） → 3. 将家用公网IP秘密注册为商业住宅代理节点对外售卖（超96%指令用于流量中继，支撑撞库盗号、广告欺诈与17亿次DDoS指令） → 4. 突破针对`RFC-1918`局域网私网IP的代理过滤限制，使外部攻击者借反向代理隧道直接穿透家用NAT路由器横向攻击内网终端

## 3. 权威披露原话与界面诱骗信号
> KrebsOnSecurity与奇安信XLab披露，感染逾180万至200万台Android电视盒与物联网终端的Popa及Kimwolf僵尸网络借免费流媒体应用卖点将家用宽带变为商业住宅代理，且Kimwolf可绕过RFC-1918私网地址限制反向穿透家庭路由器威胁内网安全。

## 4. 3B Agent 端侧防御与检测要点
在家庭网关与端侧HSDR层协同识别非认证AOSP设备建立长连接加密反向代理隧道并向本地局域网`192.168.0.0/16`、`10.0.0.0/8`等`RFC-1918`私网段发起异常内网探测流量的穿透行为，对要求侧载未签名看片插件的白牌流媒体设备实施VLAN隔离。

## 5. 权威一手信源
- [Popa Botnet on Millions of Android TV Boxes Linked to Commercial Residential Proxy Infrastructure - Krebs on Security](https://krebsonsecurity.com/2026/06/popa-botnet-linked-to-publicly-traded-israeli-firm/)
- [Kimwolf Exposed: Massive Android Botnet with 1.8 Million Infected Devices & EtherHiding C2 - QiAnXin XLab](https://blog.xlab.qianxin.com/kimwolf-botnet-en/)
- [SANS NewsBites: Kimwolf Residential Proxy Botnet Circumventing RFC-1918 Private Network Restrictions](https://www.sans.org/newsletters/newsbites/xxviii-01)
