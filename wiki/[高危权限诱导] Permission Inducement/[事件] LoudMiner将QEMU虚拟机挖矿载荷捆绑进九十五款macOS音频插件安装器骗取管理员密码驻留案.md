---
title: "[事件] LoudMiner将QEMU虚拟机挖矿载荷捆绑进九十五款macOS音频插件安装器骗取管理员密码驻留案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-06"
hop: "Hop-86A"
ui_self_check: "音乐制作人挂载破解版Ableton或VST合成器大容量磁盘映像并在安装向导中输入管理员密码完成安装，音源插件正常可用但后台常驻隐藏QEMU虚拟机跑满算力。"
---

# [事件] LoudMiner将QEMU虚拟机挖矿载荷捆绑进九十五款macOS音频插件安装器骗取管理员密码驻留案

## 0. §四.4 界面诱骗一句话自检
> 音乐制作人挂载破解版Ableton或VST合成器大容量磁盘映像并在安装向导中输入管理员密码完成安装，音源插件正常可用但后台常驻隐藏QEMU虚拟机跑满算力。

## 1. 事件摘要与核心载体
ESET披露LoudMiner利用音频制作电脑算力强、安装包体积本就庞大的特点，将QEMU虚拟化软件与Tiny Core Linux挖矿镜像捆绑进95款macOS盗版VST音乐软件（如Ableton Live、Nexus、AutoTune）安装向导包中；创作者在安装器界面输入管理员密码授权安装正常音频插件的同时，脚本静默向系统目录部署随机命名的LaunchDaemons拉起Linux虚拟机长效挖矿。

## 2. 端侧交互行为链（4 阶段）
1. 专用资源站提供Ableton与AutoTune等95款捆绑大体积虚拟机镜像的macOS音频软件安装包 → 2. 音频创作者挂载磁盘映像双击安装向导并按提示输入本机管理员密码批准安装 → 3. 安装器正常释放可用VST音源软件掩护，同时写入多条随机命名的LaunchDaemons守护项 → 4. 后台无界面启动QEMU挂载Tiny Core Linux镜像运行XMRig长效占用CPU挖矿并自动热更新

## 3. 权威披露原话与界面诱骗信号
> LoudMiner is an unusual case of a persistent cryptocurrency miner distributed for macOS and Windows that uses QEMU on macOS to mine cryptocurrency on a Tiny Core Linux virtual machine, bundled with 137 pirated copies of VST audio production software.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR审计第三方软件安装器postinstall脚本在获得管理员提权后静默释放QEMU虚拟化二进制文件并注册随机名称LaunchDaemons的行为。

## 5. 权威一手信源
- [LoudMiner: Cross-platform mining in cracked VST software](https://www.welivesecurity.com/2019/06/20/loudminer-mining-cracked-vst-software/)
