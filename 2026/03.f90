module day03
    use aoc, only: aoc_line, get_data, set_debug, printd
    implicit none
    type :: point
        integer :: x, y
    end type point

contains
    subroutine solve()
        use iso_fortran_env, only: int64
        type(aoc_line), allocatable :: lines(:)
        character(:), allocatable :: data
        integer :: x, y, side, bottom, width
        integer(int64) :: n_grid_squares

        call get_data(3, lines, data)
        n_grid_squares = 0_int64

        do y = 1, size(lines)
            width = len_trim(lines(y)%text)
            do x = 1, width
                if (lines(y)%text(x:x) /= '#') cycle

                do side = 1, min(width - x, size(lines) - y)
                    if (lines(y)%text(x+side:x+side) /= '#') cycle

                    bottom = y + side
                    if (len_trim(lines(bottom)%text) < x + side) cycle
                    if (lines(bottom)%text(x:x) /= '#') cycle
                    if (lines(bottom)%text(x+side:x+side) /= '#') cycle

                    n_grid_squares = n_grid_squares + 1
                end do
            end do
        end do

        print *, n_grid_squares
    end subroutine solve
end module day03

program day03_main
    use day03
    implicit none

    call solve()
end program day03_main
