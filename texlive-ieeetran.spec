%global tl_name ieeetran
%global tl_revision 79618

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.8b
Release:	%{tl_revision}.1
Summary:	Document class for IEEE Transactions journals and conferences
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/IEEEtran
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ieeetran.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ieeetran.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The class and its BibTeX style enable authors to produce officially-
correct output for the Institute of Electrical and Electronics Engineers
(IEEE) transactions, journals and conferences.

