---
title: "[事件] OBTS v4（Tony Lambert）《The Wild World of macOS Installers》系统拆解DMG、PKG preinstall与postinstall脚本与NPM与PyPI安装器端侧检测特征"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-10"
hop: "Hop-138B"
ui_self_check: "Red Canary研究员在OBTS v4系统归纳macOS各类安装器（DMG、PKG、NPM/PyPI/RubyGems）的恶意诱导与落盘指纹，明确以父进程Installer/package_script_service叠加preinstall/postinstall调用curl/wget或写LaunchAgents作为高置信检测锚点。"
---

# [事件] OBTS v4（Tony Lambert）《The Wild World of macOS Installers》系统拆解DMG、PKG preinstall与postinstall脚本与NPM与PyPI安装器端侧检测特征

## 0. §四.4 界面诱骗一句话自检
> Red Canary研究员在OBTS v4系统归纳macOS各类安装器（DMG、PKG、NPM/PyPI/RubyGems）的恶意诱导与落盘指纹，明确以父进程Installer/package_script_service叠加preinstall/postinstall调用curl/wget或写LaunchAgents作为高置信检测锚点。

## 1. 事件摘要与核心载体
Red Canary研究员Tony Lambert在Objective by the Sea v4发表演讲《The Wild World of macOS Installers》，全景式拆解macOS生态中四类主流软件分发与诱导载体——PKG安装器、DMG磁盘镜像（类比Windows VHD自带独立文件系统）以及面向开发者的NPM、PyPI（pip/pip3）与RubyGems包管理器：针对假安装器检测噪声大的实战痛点，研究提炼出一套高信噪比端侧行为特征：重点关联父进程为Installer、installer或package_script_service且命令行含preinstall/postinstall时触发的三类高危动作——写入Shell Profile或LaunchAgents持久化、调用curl/wget/urllib动态拉取远端载荷、以及拉起额外隐蔽脚本。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者针对普通Mac用户投递伪装DMG/PKG安装器，或针对开发者投递投毒的NPM/PyPI/RubyGems软件包 → 2. 诱导用户双击安装或执行pip/npm安装命令，激活package_script_service执行preinstall/postinstall脚本 → 3. 安装脚本在后台调用curl/wget拉取二阶段未签名载荷并写入~/.zshrc或~/Library/LaunchAgents实现持久化 → 4. 混迹于海量正常软件安装噪声中规避粗粒度查杀

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v4提炼出父进程Installer/package_script_service执行preinstall/postinstall脚本期间突发curl/wget下载或写入LaunchAgents与Shell Profile作为核心恶意安装器指纹。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应在ESF进程树中重点关联Installer/package_script_service及pip/npm子进程突发curl/wget下载外联与写入~/Library/LaunchAgents的复合行为链。

## 5. 权威一手信源
- [The Wild World of macOS Installers - OBTS v4 (Tony Lambert)](https://objectivebythesea.org/v4/talks/OBTS_v4_tLambert.pdf)
