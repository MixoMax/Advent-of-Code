module aoc
    use, intrinsic :: iso_fortran_env, only: error_unit, output_unit
    implicit none
    private
    public :: aoc_line, get_data, printd, set_debug, get_debug

    ! Each line owns its length, so blank lines and trailing spaces survive.
    type :: aoc_line
        character(:), allocatable :: text
    end type aoc_line

    logical :: debug_enabled = .false.
    character, parameter :: lf = achar(10), cr = achar(13)
    ! ASCII line boundaries and whitespace recognized by Python.
    character(*), parameter :: breaks = lf // achar(11) // achar(12) // &
        achar(28) // achar(29) // achar(30)
    character(*), parameter :: whitespace = ' ' // achar(9) // breaks // cr // achar(31)

contains

    subroutine get_data(day_num, lines, data_str, year_num, strip)
        integer, intent(in) :: day_num
        type(aoc_line), allocatable, intent(out) :: lines(:)
        character(:), allocatable, intent(out) :: data_str
        integer, optional, intent(in) :: year_num
        logical, optional, intent(in) :: strip

        integer :: year, unit, file_size, stat, nlines, pass, first, last, offset
        logical :: do_strip, exists
        character(32) :: day_text, year_text
        character(256) :: message
        character(:), allocatable :: path, fallback

        year = 2026
        if (present(year_num)) year = year_num
        do_strip = .true.
        if (present(strip)) do_strip = strip

        write(day_text, '(i0)') day_num
        fallback = './data/' // trim(day_text) // '.txt'
        path = fallback
        if (year /= -1) then
            write(year_text, '(i0)') year
            path = './' // trim(year_text) // '/data/' // trim(day_text) // '.txt'
            inquire(file=path, exist=exists)
            if (.not. exists) path = fallback
        end if

        inquire(file=path, exist=exists)
        if (.not. exists) then
            write(error_unit, '(a)') 'Data for day ' // trim(day_text) // ' not found.'
            write(error_unit, '(a)') 'Create ' // path // ' and paste your puzzle input there.'
            error stop 1
        end if

        open(newunit=unit, file=path, status='old', action='read', access='stream', &
             form='unformatted', iostat=stat, iomsg=message)
        if (stat /= 0) call io_error(path, message)
        inquire(unit=unit, size=file_size, iostat=stat, iomsg=message)
        if (stat /= 0) call io_error(path, message)
        if (file_size < 0) call io_error(path, 'Cannot determine file size.')
        allocate(character(file_size) :: data_str)
        if (file_size > 0) then
            read(unit, iostat=stat, iomsg=message) data_str
            if (stat /= 0) call io_error(path, message)
        end if
        close(unit)
        call normalize_newlines(data_str)

        ! Count first, then allocate exactly once and fill the array.
        do pass = 1, 2
            nlines = 0
            first = 1
            do while (first <= len(data_str))
                offset = scan(data_str(first:), breaks)
                last = len(data_str)
                if (offset > 0) last = first + offset - 2
                if (do_strip) then
                    last = first - 1 + verify(data_str(first:last), whitespace, back=.true.)
                end if
                if (.not. do_strip .or. last >= first) then
                    nlines = nlines + 1
                    if (pass == 2) lines(nlines)%text = data_str(first:last)
                end if
                if (offset == 0) exit
                first = first + offset
            end do
            if (pass == 1) allocate(lines(nlines))
        end do

        if (do_strip) then
            last = verify(data_str, whitespace, back=.true.)
            if (last < len(data_str)) data_str = data_str(:last)
        end if
    end subroutine get_data

    ! Match text-mode input: CRLF and bare CR each become one LF.
    subroutine normalize_newlines(text)
        character(:), allocatable, intent(inout) :: text
        integer :: src, dst

        src = index(text, cr)
        if (src == 0) return
        dst = src
        do while (src <= len(text))
            if (text(src:src) == cr) then
                text(dst:dst) = lf
                if (src < len(text)) then
                    if (text(src+1:src+1) == lf) src = src + 1
                end if
            else
                text(dst:dst) = text(src:src)
            end if
            src = src + 1
            dst = dst + 1
        end do
        if (dst-1 < len(text)) text = text(:dst-1)
    end subroutine normalize_newlines

    subroutine io_error(path, message)
        character(*), intent(in) :: path, message
        write(error_unit, '(a)') path // ': ' // trim(message)
        error stop 1
    end subroutine io_error

    subroutine printd(message)
        character(*), intent(in) :: message
        if (debug_enabled) write(output_unit, '(a)') message
    end subroutine printd

    subroutine set_debug(debug)
        logical, intent(in) :: debug
        debug_enabled = debug
    end subroutine set_debug

    logical function get_debug()
        get_debug = debug_enabled
    end function get_debug

end module aoc
