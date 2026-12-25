# TODO: use gtk4-update-icon-cache
Summary:	GNOME Nibbles - classic snake game
Summary(pl.UTF-8):	Nibbles dla GNOME - klasyczna gra w węża
Name:		gnome-nibbles
Version:	4.6.3
Release:	1
License:	GPL v3+
Group:		X11/Applications/Games
Source0:	https://download.gnome.org/sources/gnome-nibbles/4.6/%{name}-%{version}.tar.xz
# Source0-md5:	ad10733b6e58454717632e626f07c20d
URL:		https://gitlab.gnome.org/GNOME/gnome-nibbles/-/wikis/home
BuildRequires:	AppStream
BuildRequires:	gettext-tools
BuildRequires:	gsound-devel >= 1.0.2
BuildRequires:	gtkmm4-devel >= 4.24.0
# -std=gnu++26
BuildRequires:	libstdc++-devel >= 6:14
BuildRequires:	meson >= 1.1
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRequires:	yelp-tools
Requires(post,postun):	gtk-update-icon-cache
Requires(post,postun):	glib2 >= 1:2.80.0
Requires:	gsound%{?_isa} >= 1.0.2
Requires:	gtkmm4%{?_isa} >= 4.24.0
Requires:	hicolor-icon-theme
Provides:	gnome-games-gnibbles = 1:%{version}-%{release}
Obsoletes:	gnome-games-gnibbles < 1:3.8.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
GNOME Nibbles is a game where the user controls a snake. The snake
moves around the board, eating diamonds while avoiding the walls
placed around it.

%description -l pl.UTF-8
GNOME Nibbles to gra, w której użytkownik steruje wężem. Wąż
przemieszcza się po planszy zjadając diamenty, unikając zderzeń ze
ścianami.

%prep
%setup -q

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%find_lang %{name} --with-gnome

%clean
rm -rf $RPM_BUILD_ROOT

%post
%glib_compile_schemas
%update_icon_cache hicolor

%postun
%glib_compile_schemas
%update_icon_cache hicolor

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc NEWS
%attr(755,root,root) %{_bindir}/gnome-nibbles
%{_datadir}/dbus-1/services/org.gnome.Nibbles.service
%{_datadir}/glib-2.0/schemas/org.gnome.Nibbles.gschema.xml
%{_datadir}/gnome-nibbles
%{_datadir}/metainfo/org.gnome.Nibbles.metainfo.xml
%{_desktopdir}/org.gnome.Nibbles.desktop
%{_iconsdir}/hicolor/scalable/apps/org.gnome.Nibbles.svg
%{_iconsdir}/hicolor/symbolic/apps/org.gnome.Nibbles-symbolic.svg
%{_mandir}/man6/gnome-nibbles.6*
