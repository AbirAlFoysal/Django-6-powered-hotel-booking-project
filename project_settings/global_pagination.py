from rest_framework.pagination import LimitOffsetPagination


class GlobalLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 20
    limit_query_param = 'limit'
    limit_query_description = 'Number of results to return per page.'
    offset_query_param = 'offset'
    offset_query_description = 'The initial index from which to return the results.'
    max_limit = 100
    # template = 'rest_framework/pagination/numbers.html'
