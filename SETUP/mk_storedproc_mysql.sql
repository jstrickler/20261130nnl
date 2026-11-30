use presidents;
DELIMITER //
CREATE PROCEDURE pres_full_name
(IN num int)
BEGIN
  select concat(firstname, ' ', lastname)
  from presidents
  where termnum = num;
END //
DELIMITER ;
