module day03
    use aoc, only: aoc_line, get_data, set_debug, printd
    implicit none
    type :: point
        integer :: x, y
    end type point

contains
    logical function occupied(lines, p)
        type(aoc_line), intent(in) :: lines(:)
        type(point), intent(in) :: p

        occupied = .false.
        if (p%y < 1 .or. p%y > size(lines)) return
        if (p%x < 1 .or. p%x > len(lines(p%y)%text)) return
        occupied = lines(p%y)%text(p%x:p%x) == '#'
    end function occupied

    subroutine solve()
        use iso_fortran_env, only: int64
        type(aoc_line), allocatable :: lines(:)
        character(:), allocatable :: data
        integer :: x, y, side, bottom, width
        integer(int64) :: n_grid_squares
        type(point), allocatable :: points(:)
        integer :: n_points
        type(point) :: p1, p2, p3_1, p3_2, p4
        integer ::  n_squares, i, j, k, l
        integer :: dx, dy

        call get_data(3, lines, data)
        n_grid_squares = 0_int64

        n_points = 0
        do y = 1, size(lines)
            width = len_trim(lines(y)%text)
            do x = 1, width
                if (lines(y)%text(x:x) /= '#') cycle
                n_points = n_points + 1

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

        allocate(points(n_points))
        n_points = 0

        do y = 1, size(lines)
            do x = 1, len_trim(lines(y)%text)
                if (lines(y)%text(x:x) /= '#') cycle
                n_points = n_points + 1
                points(n_points) = point(x, y)
            end do
        end do

        do i = 1, n_points
            p1 = points(i)
            do j = i + 1, n_points
                p2 = points(j)
                dx = p2%x - p1%x
                dy = p2%y - p1%y
                p3_1 = point(p1%x + dy, p1%y - dx)
                p3_2 = point(p1%x - dy, p1%y + dx)

                p4 = point(p3_1%x + dx, p3_1%y + dy)
                if (occupied(lines, p3_1) .and. occupied(lines, p4)) then
                    n_squares = n_squares + 1
                end if

                p4 = point(p3_2%x + dx, p3_2%y + dy)
                if (occupied(lines, p3_2) .and. occupied(lines, p4)) then
                    n_squares = n_squares + 1
                end if

            end do
        end do
        print *, n_squares / 4
        end subroutine solve
end module day03

program day03_main
    use day03
    implicit none

    call solve()
end program day03_main
