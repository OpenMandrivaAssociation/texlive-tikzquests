%global tl_name tikzquests
%global tl_revision 77050

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.3
Release:	%{tl_revision}.1
Summary:	A parametric questions repositories framework
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/tikzquests
License:	lppl1.3c agpl3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tikzquests.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tikzquests.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a framework for building parametric questions' repositories,
which can be further used to construct parametric questions for exams.
Unlike other packages of the kind this does not try to enforce any pre-
defined presentation format, focusing only on how to set a repository of
questions and use them.

